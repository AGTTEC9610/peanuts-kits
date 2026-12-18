# SPDX-License-Identifier: GPL-3.0-only
# Copyright (C) 2026 davdxpx
#Requires -Version 7

<#
.SYNOPSIS
    Everything a maintainer sets up once for peanuts-kits (and again every 90 days for the release key), in one run.

.DESCRIPTION
    1. Checks the tools: git, gh (signed in, admin of the repository), 7-Zip, cargo.
    2. Builds pnk-keys at the commit core.lock names.
    3. The key ceremony, in a temporary trust folder that is wiped at the end:
         - asks for the root archive's password and the root key's passphrase once, at the start (paste works);
         - opens the root archive and checks its key id against trust/public/root_keys.toml;
         - makes a new release key kits-ci with a generated passphrase;
         - delegates it as trusted_ci for 90 days and writes the root's certificate for it;
         - verifies the trust folder and exports its public files.
    4. Puts trust/public/* and trust/certs/kits-ci.cert into this checkout and commits them (a new branch and pull request when this
       checkout is on main; otherwise on the current branch), and pushes.
    5. GitHub: the environment kits-release (required reviewers, main only, the secrets KITS_CI_KEY and KITS_CI_PASSPHRASE), the rulesets of
       .github/rulesets/, Discussions off, the read-only default workflow token, private vulnerability reporting, every label of
       .github/labels.yml.
    6. Writes OutDir\1PASSWORD.txt (what to store, field by field), OutDir\SUMMARY.txt, the encrypted key file and the certificate, and
       at the end offers to wipe what holds a secret.

    The root key file never leaves the temporary folder. The release key's passphrase is written only to 1PASSWORD.txt and the GitHub
    secret.

.PARAMETER RootArchive
    The root key's 7-Zip archive (scripts/create-master-key.ps1 of pnk-crates made it).

.PARAMETER OutDir
    Where the results go. Defaults to Desktop\peanuts-kits-setup-<date>.

.PARAMETER Repo
    owner/name of the repository.

.PARAMETER Reviewers
    GitHub logins who approve a release run (environment kits-release).

.PARAMETER Only
    Run only some parts: Keys, Commit, GitHub. Default: all.

.PARAMETER DryRun
    Say what would happen, change nothing.

.PARAMETER RootKeys
    The root public key the archive must hold. Defaults to trust/public/root_keys.toml (the app's).

.PARAMETER PnkKeysExe
    A pnk-keys.exe built before (for -Only Keys on an offline computer, which cannot build it). Default: built here at core.lock's commit.

.PARAMETER TestPassphraseFile
    Tests only, with a throwaway root (create-master-key.ps1 -TestPassphraseFile): the file's first line is the archive password and the
    root key passphrase, without prompts. Never for the real root.

.EXAMPLE
    pwsh -File scripts\setup-maintainer.ps1
.EXAMPLE
    pwsh -File scripts\setup-maintainer.ps1 -Only GitHub        # only the repository settings (environment, rulesets, labels ...)
.EXAMPLE
    # The strict way: the root never on a computer that goes online.
    pwsh -File scripts\setup-maintainer.ps1 -Only Keys -PnkKeysExe E:\pnk-keys.exe -OutDir E:\setup    # on the offline computer
    pwsh -File scripts\setup-maintainer.ps1 -Only Commit,GitHub -OutDir E:\setup                       # then online
#>
[CmdletBinding()]
param(
    [string]$RootArchive = (Join-Path ([Environment]::GetFolderPath('Desktop')) 'pnk-root-key\peanuts-root-SECRET.7z'),
    [string]$OutDir = (Join-Path ([Environment]::GetFolderPath('Desktop')) ("peanuts-kits-setup-" + (Get-Date -Format 'yyyy-MM-dd'))),
    [string]$Repo = 'davdxpx/peanuts-kits',
    [string[]]$Reviewers = @('davdxpx', 'igawa6'),
    [ValidateSet('Keys', 'Commit', 'GitHub')][string[]]$Only = @('Keys', 'Commit', 'GitHub'),
    [switch]$DryRun,
    [string]$RootKeys = (Join-Path (Split-Path -Parent $PSScriptRoot) 'trust\public\root_keys.toml'),
    [string]$TestPassphraseFile,
    [string]$PnkKeysExe
)

$ErrorActionPreference = 'Stop'
Set-StrictMode -Version Latest
$env:GODEBUG = 'tlsmlkem=0'   # gh can hang in the TLS handshake on this kind of setup; harmless elsewhere

$RootName = 'peanuts-root'
$KeyName = 'kits-ci'
$Days = 90
$Env = 'kits-release'
$repoDir = Split-Path -Parent $PSScriptRoot
$summary = [System.Collections.Generic.List[string]]::new()

function Step([string]$Text) { Write-Host ''; Write-Host "==> $Text" -ForegroundColor Cyan; $summary.Add("== $Text") }
function Note([string]$Text) { Write-Host "    $Text"; $summary.Add("   $Text") }
function Assert-Exit([string]$What) { if ($LASTEXITCODE -ne 0) { throw "$What failed (exit code $LASTEXITCODE)" } }
function Run([string]$What, [scriptblock]$Do) {
    if ($DryRun) { Note "(dry run) $What"; return }
    & $Do
}
function Wipe([string]$Path) {
    if (-not (Test-Path -LiteralPath $Path)) { return }
    Get-ChildItem -LiteralPath $Path -Recurse -File -Force | ForEach-Object {
        $junk = [byte[]]::new([Math]::Max($_.Length, 1))
        [Security.Cryptography.RandomNumberGenerator]::Fill($junk)
        [IO.File]::WriteAllBytes($_.FullName, $junk)
    }
    Remove-Item -LiteralPath $Path -Recurse -Force
}
function Lock([string]$Section, [string]$Key) {
    $text = Get-Content -LiteralPath (Join-Path $repoDir 'core.lock') -Raw
    $m = [regex]::Match($text, "(?ms)^\[$Section\].*?^$Key\s*=\s*`"([^`"]+)`"")
    if (-not $m.Success) { throw "core.lock has no $Section.$Key" }
    $m.Groups[1].Value
}
function New-Passphrase {
    $bytes = [byte[]]::new(30)
    [Security.Cryptography.RandomNumberGenerator]::Fill($bytes)
    [Convert]::ToBase64String($bytes).Replace('+', '-').Replace('/', '_')   # 40 characters, no padding
}

# ---------------------------------------------------------------- 1. tools
if ($TestPassphraseFile) { Write-Warning 'TEST MODE: passwords from a file. Only for a throwaway root.' }
Step 'Tools'
$online = ('Commit' -in $Only) -or ('GitHub' -in $Only)
foreach ($t in @('git', 'gh') * $online + @('cargo') * (-not $PnkKeysExe -and 'Keys' -in $Only)) {
    if (-not (Get-Command $t -ErrorAction SilentlyContinue)) { throw "$t is not installed or not in PATH" }
}
$sevenZip = (Get-Command 7z.exe -ErrorAction SilentlyContinue)?.Source
if (-not $sevenZip) { foreach ($c in @("$env:ProgramFiles\7-Zip\7z.exe", "${env:ProgramFiles(x86)}\7-Zip\7z.exe")) { if ($c -and (Test-Path -LiteralPath $c)) { $sevenZip = $c; break } } }
if ('Keys' -in $Only -and -not $sevenZip) { throw '7-Zip (7z.exe) is needed to open the root archive: https://www.7-zip.org/' }
if ($online) {
    gh auth status 2>&1 | Out-Null; Assert-Exit 'gh auth status (run gh auth login)'
    $me = gh api user --jq .login; Assert-Exit 'gh api user'
    $admin = gh api "repos/$Repo" --jq .permissions.admin; Assert-Exit "gh api repos/$Repo"
    if ($admin -ne 'true') { throw "$me is not an admin of $Repo" }
    Note "gh: $me, admin of $Repo"
}
New-Item -ItemType Directory -Force -Path $OutDir | Out-Null
Note "Results: $OutDir"

$keyFile = Join-Path $OutDir "$KeyName.key"
$certFile = Join-Path $OutDir "$KeyName.cert"
$publicOut = Join-Path $OutDir 'public'
$pass = $null
$keyId = $null
$fingerprint = $null
$expires = (Get-Date).ToUniversalTime().AddDays($Days).ToString('yyyy-MM-dd')

# ---------------------------------------------------------------- 2. + 3. keys
if ('Keys' -in $Only) {
    if (-not (Test-Path -LiteralPath $RootArchive)) { throw "The root archive is not at $RootArchive (give -RootArchive)" }
    if (Test-Path -LiteralPath $keyFile) { throw "$keyFile already exists: a release key was made here already. Use another -OutDir." }
    $pnkCommit = Lock 'pnk_crates' 'commit'
    $tools = Join-Path ([IO.Path]::GetTempPath()) "pnk-keys-$($pnkCommit.Substring(0, 12))"
    $exe = if ($PnkKeysExe) { $PnkKeysExe } else { Join-Path $tools 'bin\pnk-keys.exe' }
    Step "pnk-keys at pnk-crates $($pnkCommit.Substring(0, 12))"
    if (Test-Path -LiteralPath $exe) { Note "using $exe" }
    else {
        Run "cargo install pnk-keys --rev $pnkCommit" {
            cargo install --locked --git https://github.com/davdxpx/pnk-crates --rev $pnkCommit pnk-keys --root $tools
            Assert-Exit 'cargo install pnk-keys'
        }
    }

    # Both root secrets are asked here, once, by PowerShell (pasting works: Ctrl+V or a right click), and handed to 7-Zip and pnk-keys
    # by the script, so no other tool asks. In test mode they come from the test file.
    function Read-Secret([string]$Prompt) {
        $s = Read-Host $Prompt -AsSecureString
        [Net.NetworkCredential]::new('', $s).Password
    }
    if ($TestPassphraseFile) {
        $archivePass = $rootPass = (Get-Content -LiteralPath $TestPassphraseFile -TotalCount 1)
    } elseif (-not $DryRun) {
        Write-Host ''
        Write-Host '    The root key was made with two passwords: one for the 7-Zip archive, one for the key inside (pnk-keys). Most people' -ForegroundColor Yellow
        Write-Host '    used the same for both. Paste with Ctrl+V (or a right click), then Enter; nothing is shown.' -ForegroundColor Yellow
        $archivePass = Read-Secret '    1/2 password of the archive peanuts-root-SECRET.7z'
        $rootPass = Read-Secret '    2/2 password of the root key (just Enter: the same as 1/2)'
        if (-not $rootPass) { $rootPass = $archivePass }
        if (-not $archivePass) { throw 'An empty password: nothing was changed. Run again.' }
    }
    $tmp = Join-Path ([IO.Path]::GetTempPath()) ("pnk-ceremony-" + [guid]::NewGuid().ToString('N'))
    $trust = Join-Path $tmp 'trust'
    $rootDir = Join-Path $tmp 'root'
    $passFile = Join-Path $tmp 'pass'
    $rootPassFile = Join-Path $tmp 'rootpass'
    Remove-Item Env:\PNK_KEYS_PASSPHRASE_FILE, Env:\PNK_KEYS_NEW_PASSPHRASE_FILE -ErrorAction SilentlyContinue
    try {
        Step 'Key ceremony'
        Run 'open the root archive, make kits-ci, delegate, certify, verify, export' {
            New-Item -ItemType Directory -Force -Path $rootDir | Out-Null
            & $exe init $trust | Out-Null; Assert-Exit 'pnk-keys init'
            & $sevenZip x $RootArchive "-o$rootDir" -y "-p$archivePass" | Out-Null
            Assert-Exit '7-Zip: the archive password (1/2) is wrong. Nothing was changed; run again'
            Copy-Item -LiteralPath (Join-Path $rootDir "$RootName.key") -Destination (Join-Path $trust 'private')
            Copy-Item -LiteralPath (Join-Path $rootDir 'root_keys.toml') -Destination (Join-Path $trust 'public') -Force
            $want = Get-Content -LiteralPath $RootKeys -Raw
            $got = Get-Content -LiteralPath (Join-Path $trust 'public\root_keys.toml') -Raw
            if (([regex]::Match($want, '([0-9a-f]{16})\s*=')).Groups[1].Value -ne ([regex]::Match($got, '([0-9a-f]{16})\s*=')).Groups[1].Value) {
                throw 'The archive holds another root key than trust/public/root_keys.toml (the app''s): stop.'
            }
            foreach ($f in 'delegations.toml', 'revocations.toml', 'issued.toml') {   # keep the serials and the log of earlier ceremonies
                $p = Join-Path $repoDir "trust\public\$f"
                if (Test-Path -LiteralPath $p) { Copy-Item -LiteralPath $p -Destination (Join-Path $trust 'public') -Force }
            }

            $script:pass = New-Passphrase
            [IO.File]::WriteAllText($passFile, $script:pass + "`n")
            $env:PNK_KEYS_PASSPHRASE_FILE = $passFile   # only for the new key: its passphrase is the generated one
            $out = & $exe key new $trust --name $KeyName; Assert-Exit 'pnk-keys key new'
            Remove-Item Env:\PNK_KEYS_PASSPHRASE_FILE
            $script:keyId = ($out | Select-String -Pattern 'key id:\s+(\S+)').Matches[0].Groups[1].Value
            $script:fingerprint = ($out | Select-String -Pattern 'fingerprint:\s+(.+)$').Matches[0].Groups[1].Value.Trim()
            Note "release key $KeyName`: $($script:keyId)"

            [IO.File]::WriteAllText($rootPassFile, $rootPass + "`n")
            $env:PNK_KEYS_PASSPHRASE_FILE = $rootPassFile   # the root key's passphrase, for delegate and cert
            & $exe delegate $trust --root $RootName --key $KeyName --role trusted_ci --all-titles --days $Days --note "peanuts-kits release key, $(Get-Date -Format 'yyyy-MM-dd')"
            Assert-Exit 'pnk-keys delegate: the root key password (2/2) is likely wrong, the archive one was right. Nothing was changed on GitHub or in the repository; run again with the other password at 2/2'
            & $exe cert $trust --root $RootName --key $KeyName --role trusted_ci --days $Days --out $certFile; Assert-Exit 'pnk-keys cert'
            Remove-Item Env:\PNK_KEYS_PASSPHRASE_FILE -ErrorAction SilentlyContinue
            & $exe verify $trust; Assert-Exit 'pnk-keys verify'
            & $exe export $trust --out $publicOut; Assert-Exit 'pnk-keys export'
            if (Test-Path -LiteralPath (Join-Path $trust 'public\issued.toml')) { Copy-Item -LiteralPath (Join-Path $trust 'public\issued.toml') -Destination $publicOut -Force }
            Copy-Item -LiteralPath (Join-Path $trust "private\$KeyName.key") -Destination $keyFile
            Note "delegated as trusted_ci until $expires; certificate $certFile"
        }
    }
    finally {
        Remove-Item Env:\PNK_KEYS_PASSPHRASE_FILE -ErrorAction SilentlyContinue
        Wipe $tmp   # the root key file, both passphrase files, the trust folder
        $archivePass = $rootPass = $null
    }
}

# ---------------------------------------------------------------- 4. commit the public half
if ('Commit' -in $Only) {
    Step 'Public trust files into the repository'
    if (-not $DryRun -and -not (Test-Path -LiteralPath $certFile)) { throw "No ${certFile}: run the Keys part first (or give the -OutDir of that run)" }
    Run 'copy, commit and push' {
        Push-Location $repoDir
        try {
            $branch = git rev-parse --abbrev-ref HEAD
            if ($branch -eq 'main') {
                $branch = "trust-$KeyName-$(Get-Date -Format 'yyyy-MM-dd')"
                git switch -c $branch; Assert-Exit 'git switch'
            }
            New-Item -ItemType Directory -Force -Path 'trust\public', 'trust\certs' | Out-Null
            Get-ChildItem -LiteralPath $publicOut -File | ForEach-Object { Copy-Item -LiteralPath $_.FullName -Destination 'trust\public' -Force }
            Copy-Item -LiteralPath $certFile -Destination "trust\certs\$KeyName.cert" -Force
            git add trust; Assert-Exit 'git add'
            git commit -m "Trust: release key $KeyName ($keyId), trusted_ci until $expires" -m "Delegated and certified by $RootName with pnk-keys; public files exported by pnk-keys export."
            Assert-Exit 'git commit'
            git push -u origin $branch; Assert-Exit 'git push'
            Note "committed and pushed on $branch"
            if ($branch -like 'trust-*') {
                gh pr create --repo $Repo --base main --head $branch --title "Trust: release key $KeyName, until $expires" `
                    --body "The release key's delegation, certificate and the exported public trust files (peanuts-docs/maintainers/keys.md)."
                Assert-Exit 'gh pr create'
            }
        }
        finally { Pop-Location }
    }
}

# ---------------------------------------------------------------- 5. GitHub settings
if ('GitHub' -in $Only) {
    Step "Environment $Env"
    $ids = foreach ($r in $Reviewers) { gh api "users/$r" --jq .id; Assert-Exit "gh api users/$r" }
    $body = @{
        wait_timer               = 0
        prevent_self_review      = $false
        reviewers                = @($ids | ForEach-Object { @{ type = 'User'; id = [int64]$_ } })
        deployment_branch_policy = @{ protected_branches = $false; custom_branch_policies = $true }
    } | ConvertTo-Json -Depth 5
    Run "required reviewers $($Reviewers -join ', '), main only" {
        $body | gh api -X PUT "repos/$Repo/environments/$Env" --input - | Out-Null; Assert-Exit 'environment'
        $have = gh api "repos/$Repo/environments/$Env/deployment-branch-policies" --jq '.branch_policies[].name'
        if ('main' -notin @($have)) { gh api -X POST "repos/$Repo/environments/$Env/deployment-branch-policies" -f name=main -f type=branch | Out-Null; Assert-Exit 'branch policy' }
    }
    if (Test-Path -LiteralPath $keyFile) {
        if (-not $pass) {
            $secure = Read-Host "Passphrase of $KeyName (from 1Password: peanuts-kits release key)" -AsSecureString
            $pass = [Runtime.InteropServices.Marshal]::PtrToStringUni([Runtime.InteropServices.Marshal]::SecureStringToBSTR($secure))
        }
        Run 'secrets KITS_CI_KEY and KITS_CI_PASSPHRASE' {
            Get-Content -LiteralPath $keyFile -Raw | gh secret set KITS_CI_KEY --env $Env --repo $Repo; Assert-Exit 'secret KITS_CI_KEY'
            gh secret set KITS_CI_PASSPHRASE --env $Env --repo $Repo --body $pass; Assert-Exit 'secret KITS_CI_PASSPHRASE'
            Note 'secrets set'
        }
    } else { Note "no $keyFile here: secrets left as they are" }

    Step 'Rulesets'
    $existing = gh api "repos/$Repo/rulesets" --jq '.[] | "\(.id)\t\(.name)"' 2>$null
    foreach ($f in Get-ChildItem -LiteralPath (Join-Path $repoDir '.github\rulesets') -Filter *.json) {
        $name = (Get-Content -LiteralPath $f.FullName -Raw | ConvertFrom-Json).name
        $id = @($existing) | Where-Object { $_ -and $_.Split("`t")[1] -eq $name } | ForEach-Object { $_.Split("`t")[0] } | Select-Object -First 1
        Run "ruleset '$name' ($($f.Name))" {
            if ($id) { gh api -X PUT "repos/$Repo/rulesets/$id" --input $f.FullName | Out-Null } else { gh api -X POST "repos/$Repo/rulesets" --input $f.FullName | Out-Null }
            Assert-Exit "ruleset $name"
            Note "ruleset '$name' $(if ($id) { 'updated' } else { 'made' })"
        }
    }

    Step 'Repository settings'
    Run 'Discussions off (questions go to the Discord), read-only workflow token, private vulnerability reporting' {
        gh api -X PATCH "repos/$Repo" -F has_discussions=false | Out-Null; Assert-Exit 'discussions'
        gh api -X PUT "repos/$Repo/actions/permissions/workflow" -f default_workflow_permissions=read -F can_approve_pull_request_reviews=false | Out-Null
        Assert-Exit 'workflow permissions'
        gh api -X PUT "repos/$Repo/private-vulnerability-reporting" | Out-Null; Assert-Exit 'private vulnerability reporting'
        Note 'done'
    }

    Step 'Labels'
    $labels = Get-Content -LiteralPath (Join-Path $repoDir '.github\labels.yml') | ForEach-Object {
        $m = [regex]::Match($_.Trim(), '^- \{name: "?([^",]+)"?, color: ([0-9a-f]{6}), description: "([^"]*)"\}')
        if ($m.Success) { , @($m.Groups[1].Value, $m.Groups[2].Value, $m.Groups[3].Value) }
    }
    Run "$(@($labels).Count) labels" {
        foreach ($l in $labels) { gh label create $l[0] --repo $Repo --color $l[1] --description $l[2] --force | Out-Null; Assert-Exit "label $($l[0])" }
        Note "$(@($labels).Count) labels made or updated"
    }
}

# ---------------------------------------------------------------- 6. what to keep
Step 'What to keep'
$rotate = (Get-Date).ToUniversalTime().AddDays($Days - 30).ToString('yyyy-MM-dd')
if ($pass) {
    $onePassword = @"
1PASSWORD: what to store (then let this script wipe this file)
================================================================

Item 1 (new): "peanuts-kits release key (kits-ci)"   type: Password
  password      $pass
  key id        $keyId
  fingerprint   $fingerprint
  valid until   $expires   (rotate before ${rotate}: run scripts\setup-maintainer.ps1 again)
  attach file   $keyFile   (encrypted with the password above)
  attach file   $certFile
  note          Also in GitHub: $Repo > Settings > Environments > $Env > secrets KITS_CI_KEY, KITS_CI_PASSPHRASE.
                Delegated by $RootName as trusted_ci for all titles. Signs every released kit and feed.json.

Already stored? (from the root key's creation, 2026-12-17) check that 1Password has both, as TWO SEPARATE items:
Item 2: "peanuts-root archive password"   the 7-Zip password of $RootArchive
Item 3: "peanuts-root key passphrase"     the passphrase pnk-keys asked for in this run
  note on both: key id 4a264e92aec74b19, archive on two offline media (where: ...). Never in the same item as the archive.

Reminder (1Password or calendar): $rotate "peanuts-kits: renew the release key (scripts\setup-maintainer.ps1)"
"@
    [IO.File]::WriteAllText((Join-Path $OutDir '1PASSWORD.txt'), $onePassword)
    Note "1PASSWORD.txt written: $(Join-Path $OutDir '1PASSWORD.txt')"
}
$summary.Add('')
$summary.Add("Release key $KeyName $keyId valid until $expires; renew before $rotate.")
$summary.Add("Next: merge the trust pull request, then sh scripts/release.sh (peanuts-docs/maintainers/releases.md).")
[IO.File]::WriteAllLines((Join-Path $OutDir 'SUMMARY.txt'), $summary)
Note "SUMMARY.txt written"

if ($pass -and -not $DryRun) {
    Write-Host ''
    Write-Host "Open $(Join-Path $OutDir '1PASSWORD.txt') and store Item 1 in 1Password (with both files attached)." -ForegroundColor Yellow
    $a = Read-Host 'Stored? Then this wipes 1PASSWORD.txt and the key file here (the certificate and public files stay) [y/N]'
    if ($a -eq 'y') {
        Wipe (Join-Path $OutDir '1PASSWORD.txt'); Wipe $keyFile
        Write-Host 'Wiped. The release key now lives in 1Password and the GitHub environment only.'
    } else {
        Write-Host "Left as they are. Wipe them yourself once stored: $OutDir" -ForegroundColor Yellow
    }
}
Write-Host ''
Write-Host 'Done.' -ForegroundColor Green
