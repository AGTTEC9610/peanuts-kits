# Keys

The app trusts a kit at the Official tier when its `kit.sig` verifies with a key the app's root key vouches for. The keys are made and kept
with `pnk-keys` ([pnk-crates](https://github.com/davdxpx/pnk-crates), its README has every command).

| Key | Where it is | What it signs | Valid |
|---|---|---|---|
| `peanuts-root` (`4a264e92aec74b19`) | offline only: its pnk-keys trust folder, packed in an encrypted archive by the maintainer who made it | `delegations.toml`, `revocations.toml`, certificates | until replaced in an app release |
| `kits-ci` | the environment `kits-release` (`KITS_CI_KEY`, `KITS_CI_PASSPHRASE`) | every released kit (`kit.sig`) and the feed (`feed.json.sig`) | 90 days, as its delegation and certificate say |

The app carries the root's public key (`root_keys.toml`, the same as `trust/public/root_keys.toml` here). A kit carries its signature and the
root's certificate for the release key (`kit.cert`, the same as `trust/certs/kits-ci.cert`), so a phone checks the whole chain from the kit
alone: the certificate verifies with the root key, the release key is `trusted_ci`, the date is inside its window, and no revocation names it.

## The ceremony

`pwsh -File scripts/setup-maintainer.ps1` does all of it, once and again every 90 days: it opens the root archive (asking for its password),
makes the release key with a generated passphrase, delegates and certifies it (asking for the root key's passphrase), commits the public
files, sets the environment's secrets, and writes `1PASSWORD.txt` with what to store, then wipes it once stored. The root key file stays
in a temporary folder that is wiped at the end.

Run in one go, the root is opened on a computer that is online for the rest of the script. The strict way keeps it off any such computer:
`-Only Keys -PnkKeysExe <a pnk-keys.exe built before> -OutDir <a USB drive>` on an offline computer, then `-Only Commit,GitHub -OutDir
<the same drive>` online. By hand, the steps are:

```sh
pnk-keys key new  <trust> --name kits-ci                     # a new release key (first time, or when rotating)
pnk-keys delegate <trust> --root peanuts-root --key kits-ci --role trusted_ci --all-titles --days 90
pnk-keys cert     <trust> --root peanuts-root --key kits-ci --role trusted_ci --days 90 --out kits-ci.cert
pnk-keys verify   <trust>
pnk-keys export   <trust> --out public                          # root_keys.toml, delegations.toml, revocations.toml
```

Then, from a computer that may go online:

1. A pull request (label `trust`) with the new `trust/certs/kits-ci.cert` and the exported `trust/public/` files.
2. The environment's secrets: `KITS_CI_KEY` is the whole text of `private/kits-ci.key` (it is encrypted with its passphrase),
   `KITS_CI_PASSPHRASE` its passphrase. Nothing else holds them online.

The private key files never enter this repository (`.gitignore` refuses `*.key` and `private/`), the root key is opened only for the
ceremony and wiped after it, and no workflow sees the root.

## When a key is lost or exposed

1. `pnk-keys revoke <trust> --root peanuts-root --key-id <id> --reason "..."` and export: `revocations.toml` names the key, and the app
   refuses every kit it signed once it has the list.
2. Make a new release key as above and release every kit again (Kit rules and the release run take care of the rest).
3. Remove the secrets of the old key from the environment.

A lost root key cannot be revoked: a new root goes into an app release (`root_keys.toml` of the app), and the old one is dropped from it.
That is why a second maintainer may hold a second root: `root_keys.toml` takes more than one.
