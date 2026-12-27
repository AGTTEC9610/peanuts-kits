// SPDX-License-Identifier: GPL-3.0-only
// Copyright (C) 2026 davdxpx

//! A kit folder (`kits/<title ID>/`) and the `.pnk` made from it.
//!
//! The folder holds the archive's files as they are in the archive, plus files that stay in the repository:
//! `README.md` (the game's notes), `NOTES.tsv` (the kit's versions and what each changed), `tests.toml` (who played it, on what) and `extra/` (files the app
//! release and the PC builder take, which no kit carries: code, `vk_programs.bin` and `pc_build.tsv`). `kit.toml` in the
//! folder has no `[modules]` table; packing adds it from the files, so a digest is never edited by hand.

use std::collections::{BTreeMap, BTreeSet};
use std::fs;
use std::path::{Path, PathBuf};

use pnk_format::{
    MAX_ARCHIVE_BYTES, MAX_UNPACKED_BYTES, TrustPolicy, build_pnk_zip_with_cert,
    canonical_tree_digest, check_needs, is_feature_name, max_entry_bytes, module_for_path, parse_kit_manifest, sha256_hex, sign_kit_toml, unknown_words, validate_zero_game_data,
};

use crate::Res;
use crate::feed::Index;
use crate::notes::{Notes, newer, semver};
use crate::reports;

/// The cross-game fix kit's folder name (pnk-kits.md, "Fix table").
pub const FIXES_ID: &str = "fixes";
/// Files and folders of a kit folder that never go into its archive.
pub const REPO_ONLY: [&str; 4] = ["README.md", "NOTES.tsv", "extra", crate::reports::FILE];
/// What `extra/` may hold: code (the app's tools.zip carries it), `vk_programs.bin` and the PC builder's file.
pub const EXTRA_FILES: [&str; 2] = ["vk_programs.bin", "pc_build.tsv"];

pub fn is_title_id(s: &str) -> bool {
    s.len() == 16 && s.bytes().all(|b| b.is_ascii_digit() || (b'A'..=b'F').contains(&b))
}

pub fn all_ids(repo: &Path) -> Res<Vec<String>> {
    let mut ids = Vec::new();
    for e in fs::read_dir(repo.join("kits")).map_err(|e| format!("kits/: {e}"))? {
        let name = e.map_err(|e| e.to_string())?.file_name().to_string_lossy().into_owned();
        if is_title_id(&name) || name == FIXES_ID {
            ids.push(name);
        }
    }
    ids.sort();
    Ok(ids)
}

/// Every file below `dir`, by its path relative to `dir` with `/` separators, sorted by bytes.
pub fn walk(dir: &Path) -> Res<Vec<(String, PathBuf)>> {
    fn go(base: &Path, d: &Path, out: &mut Vec<(String, PathBuf)>) -> Res<()> {
        for e in fs::read_dir(d).map_err(|e| format!("{}: {e}", d.display()))? {
            let p = e.map_err(|e| e.to_string())?.path();
            if p.is_dir() {
                go(base, &p, out)?;
            } else {
                let rel = p.strip_prefix(base).unwrap().to_string_lossy().replace('\\', "/");
                out.push((rel, p));
            }
        }
        Ok(())
    }
    let mut out = Vec::new();
    if dir.is_dir() {
        go(dir, dir, &mut out)?;
    }
    out.sort_by(|a, b| a.0.as_bytes().cmp(b.0.as_bytes()));
    Ok(out)
}

/// The fields of a kit folder's `kit.toml` that kitctl itself needs.
pub struct KitToml {
    pub text: String,
    pub title_id: String,
    pub name: String,
    pub version: String,
    pub abi: toml::Table,
}

impl KitToml {
    pub fn read(dir: &Path) -> Res<Self> {
        let path = dir.join("kit.toml");
        let text = fs::read_to_string(&path).map_err(|e| format!("{}: {e}", path.display()))?;
        let doc: toml::Table = text.parse().map_err(|e| format!("{}: {e}", path.display()))?;
        let s = |k: &str| doc.get(k).and_then(|v| v.as_str()).unwrap_or("").to_string();
        let abi = doc.get("abi").and_then(|v| v.as_table()).cloned().unwrap_or_default();
        Ok(Self { title_id: s("title_id"), name: s("name"), version: s("version"), abi, text })
    }
}

/// A row of catalog/features.tsv: a feature of the app a kit can need, its first release and the game.tsv keys that need it.
pub struct Feature {
    pub name: String,
    pub app: String,
    pub keys: Vec<String>,
}

pub fn parse_features(text: &str) -> Res<Vec<Feature>> {
    let mut out: Vec<Feature> = Vec::new();
    for (i, line) in text.lines().enumerate().filter(|(_, l)| !l.is_empty() && !l.starts_with('#')) {
        let at = |m: &str| format!("catalog/features.tsv line {}: {m}", i + 1);
        let c: Vec<&str> = line.split('\t').collect();
        let [name, app, keys, _what] = c[..] else { return Err(at("a row is name, app, keys, what")) };
        if !is_feature_name(name) || !semver(app) {
            return Err(at("a feature's name is lower-case words joined by . - or _, its app a version X.Y.Z"));
        }
        if out.iter().any(|f| f.name == name) {
            return Err(at("this feature is there twice"));
        }
        let keys = keys.split(',').filter(|k| !k.is_empty()).map(String::from).collect();
        out.push(Feature { name: name.into(), app: app.into(), keys });
    }
    Ok(out)
}

/// What is wrong with a kit's `needs` and `min_app`: every name is a known feature newer than `base`, a game.tsv key that works only with a
/// feature newer than `base` has its feature named, and min_app is the newest app the needs (or engine_baseline >= 4) require.
#[cfg(test)]
pub fn needs_problems(needs: &[String], min_app: &str, keys: &BTreeSet<&str>, features: &[Feature], base: &str) -> Vec<String> {
    needs_and_baseline_problems(needs, min_app, keys, features, base, 0)
}

/// Like [`needs_problems`], also enforcing that kits with `engine_baseline >= 4` (above `0.2.3`'s epoch window) require at least `0.3.0`.
pub fn needs_and_baseline_problems(
    needs: &[String],
    min_app: &str,
    keys: &BTreeSet<&str>,
    features: &[Feature],
    base: &str,
    engine_baseline: i64,
) -> Vec<String> {
    let mut p = Vec::new();
    if let Err(e) = check_needs(needs) {
        p.push(format!("kit.toml: [abi] {e}"));
    }
    let mut app = base;
    if engine_baseline >= 4 && newer("0.3.0", app) {
        app = "0.3.0";
    }
    for n in needs {
        match features.iter().find(|f| f.name == *n) {
            Some(f) if !newer(&f.app, base) => {
                p.push(format!("kit.toml: [abi] needs {n:?} is already in {base}; omit base features from needs"));
            }
            Some(f) if newer(&f.app, app) => app = &f.app,
            Some(_) => {}
            None => p.push(format!("kit.toml: [abi] needs {n:?}, which catalog/features.tsv does not list")),
        }
    }
    for f in features.iter().filter(|f| newer(&f.app, base) && !needs.contains(&f.name)) {
        if let Some(k) = f.keys.iter().find(|k| keys.contains(k.as_str())) {
            p.push(format!("kit.toml: [abi] needs must name {:?}: game.tsv has {k}", f.name));
        }
    }
    if min_app != app {
        p.push(format!("kit.toml: [abi] min_app must be {app:?}, the first app with all the kit needs"));
    }
    p
}

/// Checks that `[capabilities]` in `kit.toml` agrees with the archive modules and does not claim unused features.
pub fn capability_problems(caps: &pnk_format::Capabilities, files: &[(String, Vec<u8>)]) -> Vec<String> {
    let has = |pred: &dyn Fn(&str) -> bool| files.iter().any(|(path, _)| pred(path));
    let has_runtime = has(&|p| p == "profile/runtime.toml");
    let has_typed_patches = has(&|p| p == "profile/patches.toml");
    let has_content = has(&|p| p.starts_with("content/"));
    let has_display = has(&|p| p.starts_with("display/"));
    let has_readers = has(&|p| p.starts_with("readers/"));
    let has_anchors = has(&|p| p == "profile/anchors.toml");
    let mut p = Vec::new();
    for (name, declared, present, what) in [
        ("runtime_tuning", caps.runtime_tuning, has_runtime, "profile/runtime.toml"),
        ("typed_patches", caps.typed_patches, has_typed_patches, "profile/patches.toml"),
        ("content_recipes", caps.content_recipes, has_content, "content/"),
        ("native_screen_fill", caps.native_screen_fill, has_display, "display/"),
        ("custom_readers", caps.custom_readers, has_readers, "readers/"),
        ("anchors", caps.anchors, has_anchors, "profile/anchors.toml"),
    ] {
        if present && !declared {
            p.push(format!("kit.toml: [capabilities] {name} must be true because {what} is present"));
        } else if declared && !present {
            p.push(format!("kit.toml: [capabilities] {name} is true but {what} is absent"));
        }
    }
    if caps.raw_code_cuts && !has_typed_patches {
        p.push("kit.toml: [capabilities] raw_code_cuts is true but profile/patches.toml is absent".into());
    }
    p
}

/// core.lock: the peanuts-native and pnk-crates commits this catalog is checked against, and the ABI every kit names.
pub struct CoreLock {
    pub abi: toml::Table,
    pub features: Vec<Feature>,
}

impl CoreLock {
    pub fn read(repo: &Path) -> Res<Self> {
        let text = fs::read_to_string(repo.join("core.lock")).map_err(|e| format!("core.lock: {e}"))?;
        let doc: toml::Table = text.parse().map_err(|e| format!("core.lock: {e}"))?;
        let abi = doc.get("abi").and_then(|v| v.as_table()).cloned().ok_or("core.lock has no [abi] table")?;
        let commit = doc.get("pnk_crates").and_then(|t| t.get("commit")).and_then(|v| v.as_str()).unwrap_or("");
        if commit.len() != 40 || !include_str!("../Cargo.toml").contains(&format!("rev = \"{commit}\"")) {
            return Err(format!("core.lock names pnk-crates {commit:?}, tools/kitctl/Cargo.toml pins another: move both together"));
        }
        let features = fs::read_to_string(repo.join("catalog/features.tsv")).map_err(|e| format!("catalog/features.tsv: {e}"))?;
        Ok(Self { abi, features: parse_features(&features)? })
    }
}

/// What a module's change asks of a phone that has the kit's game built (the manifest's `impact`).
/// shortcut: profile is always "code" (a game.tsv or patch table change may change the rewritten code);
/// split profile by key, as the app's Kits.fix does, once the app reads runtime.toml for play-only changes.
pub fn impact(module: &str) -> &'static str {
    match module {
        "profile" | "readers" => "code",
        "shaders" => "shaders",
        "display" | "content" | "mods" => "content",
        "compat" => "meta",
        _ => "play", // seeds, presets, ux
    }
}

/// The archive's payload: every file of the folder but kit.toml and the repository-only ones, by archive path.
pub fn payload(dir: &Path) -> Res<Vec<(String, Vec<u8>)>> {
    let mut out = Vec::new();
    for (rel, p) in walk(dir)? {
        let top = rel.split('/').next().unwrap();
        if rel == "kit.toml" || REPO_ONLY.contains(&top) {
            continue;
        }
        out.push((rel, fs::read(&p).map_err(|e| format!("{}: {e}", p.display()))?));
    }
    Ok(out)
}

/// kit.toml as the archive holds it: the folder's text and a `[modules]` table of the payload's digests.
pub fn sealed_toml(kit: &KitToml, files: &[(String, Vec<u8>)]) -> Res<String> {
    if kit.text.lines().any(|l| l.trim() == "[modules]") {
        return Err("kit.toml has a [modules] table: leave it out, kitctl pack writes it from the files".into());
    }
    let refs: Vec<(&str, &[u8])> = files.iter().map(|(p, b)| (p.as_str(), b.as_slice())).collect();
    let digests = canonical_tree_digest(&refs).map_err(|e| e.to_string())?;
    let mut t = kit.text.trim_end().to_string();
    t.push_str("\n\n[modules]\n");
    for (m, d) in &digests {
        t.push_str(&format!("{m} = {{ sha256 = \"{d}\", impact = \"{}\" }}\n", impact(m)));
    }
    Ok(t)
}

/// The key a release signs with: a delegated signing key and the root's certificate for it (pnk-keys).
pub struct Signer {
    seed: [u8; 32],
    cert: Vec<u8>,
}

impl Signer {
    pub fn load(key_file: &Path, cert_file: &Path) -> Res<Self> {
        let text = fs::read_to_string(key_file).map_err(|e| format!("{}: {e}", key_file.display()))?;
        let key = pnk_keys::KeyFile::parse(&text).map_err(|e| format!("{}: {e}", key_file.display()))?;
        let pass = passphrase(&key.name)?;
        let seed = key.unseal(&pass).map_err(|e| format!("{}: {e}", key_file.display()))?;
        let cert = fs::read(cert_file).map_err(|e| format!("{}: {e}", cert_file.display()))?;
        Ok(Self { seed: *seed, cert })
    }
    pub fn seed(&self) -> &[u8; 32] {
        &self.seed
    }
}

impl Drop for Signer {
    fn drop(&mut self) {
        self.seed = [0; 32];
    }
}

/// A signing key's passphrase: the first line of the file PNK_KEYS_PASSPHRASE_FILE names (CI), else asked.
pub fn passphrase(name: &str) -> Res<String> {
    if let Ok(f) = std::env::var("PNK_KEYS_PASSPHRASE_FILE") {
        let t = fs::read_to_string(&f).map_err(|e| format!("PNK_KEYS_PASSPHRASE_FILE: {e}"))?;
        return Ok(t.lines().next().unwrap_or("").to_string());
    }
    rpassword::prompt_password(format!("Passphrase of {name}: ")).map_err(|e| e.to_string())
}

/// The kit's archive bytes, signed when a signer is given.
pub fn build(dir: &Path, signer: Option<&Signer>) -> Res<(KitToml, Vec<u8>)> {
    let kit = KitToml::read(dir)?;
    let files = payload(dir)?;
    let sealed = sealed_toml(&kit, &files)?;
    let sig = signer.map(|s| sign_kit_toml(s.seed(), sealed.as_bytes()));
    let entries: Vec<(&str, &[u8], bool)> = files.iter().map(|(p, b)| (p.as_str(), b.as_slice(), true)).collect();
    let zip = build_pnk_zip_with_cert(sealed.as_bytes(), sig.as_deref(), signer.map(|s| s.cert.as_slice()), &entries)
        .map_err(|e| format!("{}: {e}", kit.title_id))?;
    Ok((kit, zip))
}

pub fn file_name(id: &str, version: &str) -> String {
    format!("{id}-{version}.pnk")
}

pub fn pack_all(repo: &Path, ids: &[String], out: &Path, signer: Option<&Signer>) -> Res<bool> {
    fs::create_dir_all(out).map_err(|e| format!("{}: {e}", out.display()))?;
    for id in ids {
        let (kit, zip) = build(&repo.join("kits").join(id), signer)?;
        let name = file_name(id, &kit.version);
        fs::write(out.join(&name), &zip).map_err(|e| format!("{name}: {e}"))?;
        println!("{name}\t{}\t{}", zip.len(), sha256_hex(&zip));
    }
    Ok(true)
}

/// Every problem of one kit folder, in words a contributor can act on. Empty: the kit is good.
pub fn check(repo: &Path, id: &str, lock: &CoreLock, index: Option<&Index>) -> Vec<String> {
    let dir = repo.join("kits").join(id);
    let mut p = Vec::new();
    let kit = match KitToml::read(&dir) {
        Ok(k) => k,
        Err(e) => return vec![e],
    };
    if id != FIXES_ID && kit.title_id != id {
        p.push(format!("kit.toml: title_id is {:?}, the folder is {id}", kit.title_id));
    }
    for (k, want) in lock.abi.iter().filter(|(k, _)| *k != "min_app") {
        if kit.abi.get(k) != Some(want) {
            p.push(format!("kit.toml: [abi] {k} must be {want} as core.lock names it (a core bump moves every kit at once)"));
        }
    }
    let files = match payload(&dir) {
        Ok(f) => f,
        Err(e) => return vec![e],
    };
    let needs: Vec<String> = match kit.abi.get("needs").map(|v| v.clone().try_into()) {
        None => Vec::new(),
        Some(Ok(n)) => n,
        Some(Err(_)) => return vec!["kit.toml: [abi] needs must be a list of feature names".into()],
    };
    let game_tsv = files.iter().find(|(f, _)| f == "profile/game.tsv").map(|(_, b)| String::from_utf8_lossy(b)).unwrap_or_default();
    let keys: BTreeSet<&str> =
        game_tsv.lines().filter(|l| !l.starts_with('#')).filter_map(|l| l.split('\t').next()).map(str::trim).collect();
    let text = |t: &toml::Table| t.get("min_app").and_then(|v| v.as_str()).unwrap_or("").to_string();
    let baseline = |v: Option<&str>| v.and_then(|v| v.trim().parse::<i64>().ok()).unwrap_or(0);
    let in_profile = baseline(game_tsv.lines().find_map(|l| l.strip_prefix("baseline\t")));
    let in_manifest = kit.abi.get("engine_baseline").and_then(|v| v.as_integer()).unwrap_or(0);
    if in_profile != in_manifest {
        p.push(format!("kit.toml: [abi] engine_baseline is {in_manifest}, game.tsv says baseline {in_profile}: both say the same"));
    }
    p.extend(needs_and_baseline_problems(&needs, &text(&kit.abi), &keys, &lock.features, &text(&lock.abi), in_manifest));
    let mut total = 0usize;
    for (path, bytes) in &files {
        total += bytes.len();
        if module_for_path(path).is_none() {
            p.push(format!("{path}: not part of a .pnk module (profile/, shaders/, seeds/, display/, presets/, ux/, content/, compat/, mods/, readers/, compat.toml)"));
        }
        if let Err(e) = validate_zero_game_data(path) {
            p.push(format!("{path}: {e}"));
        }
        if path.ends_with(".py") {
            p.push(format!("{path}: code goes in extra/ (the app's own tools carry it), a kit holds data only"));
        }
        let limit = max_entry_bytes(path);
        if (path.ends_with(".tsv") || path.ends_with(".toml")) && bytes.len() > limit {
            p.push(format!("{path}: {} MiB, the app takes {} MiB for this file", mib(bytes.len()), mib(limit)));
        }
    }
    if total > MAX_UNPACKED_BYTES {
        p.push(format!("the kit's files are {} MiB, a .pnk may unpack to {} MiB", mib(total), mib(MAX_UNPACKED_BYTES)));
    }
    for (rel, _) in walk(&dir.join("extra")).unwrap_or_default() {
        let ok = rel.ends_with(".py") || EXTRA_FILES.contains(&rel.as_str()) || rel.starts_with("mod_ports/");
        if !ok {
            p.push(format!("extra/{rel}: extra/ holds code, {} and mod_ports/ only", EXTRA_FILES.join(", ")));
        }
    }
    if !dir.join("README.md").is_file() {
        p.push("README.md is missing: the game's notes (what it is, what works, what was checked)".into());
    }
    match Notes::read(&dir.join("NOTES.tsv")) {
        Ok(n) => {
            p.extend(n.problems());
            match n.latest() {
                Some(v) if v.version != kit.version => p.push(format!(
                    "NOTES.tsv: its newest version is {}, kit.toml says {}: a change gets a new version in both",
                    v.version, kit.version
                )),
                None => p.push("NOTES.tsv has no version row".into()),
                _ => {}
            }
        }
        Err(e) => p.push(e),
    }
    // runtime.toml is game.tsv in pnk-profile's form: the two never say different things (kitctl runtime writes it again).
    if let (Some((_, tsv)), Some((_, rt))) =
        (files.iter().find(|(f, _)| f == "profile/game.tsv"), files.iter().find(|(f, _)| f == "profile/runtime.toml"))
    {
        match runtime_of(id, tsv) {
            Ok(want) if want.as_bytes() != rt.as_slice() => {
                p.push(format!("profile/runtime.toml is not what profile/game.tsv converts to: run kitctl runtime {id}"))
            }
            Err(e) => p.push(e),
            _ => {}
        }
    }
    match files.iter().find(|(f, _)| f == "profile/runtime.toml") {
        Some((_, b)) => match pnk_profile::parse_runtime_toml(b) {
            Ok(rt) => {
                let baseline = kit.abi.get("engine_baseline").and_then(|v| v.as_integer()).unwrap_or(0) as u32;
                let bin = pnk_profile::compile_profile_bin(&rt, baseline);
                if let Err(e) = pnk_profile::verify_profile_bin(&bin) {
                    p.push(format!("profile/runtime.toml: its profile.bin does not verify: {e:?}"));
                }
            }
            Err(e) => p.push(format!("profile/runtime.toml: {e}")),
        },
        None if id != FIXES_ID => p.push("profile/runtime.toml is missing".into()),
        None => {}
    }
    if !p.is_empty() {
        return p;
    }
    // The archive as a phone gets it: built, then read back by pnk-crates with no trust (a pull request's kit is unsigned).
    match build(&dir, None) {
        Ok((_, zip)) => {
            if zip.len() > MAX_ARCHIVE_BYTES {
                p.push(format!("the .pnk is {} MiB, the app takes {} MiB", mib(zip.len()), mib(MAX_ARCHIVE_BYTES)));
            }
            let sealed = sealed_toml(&kit, &files).unwrap_or_default();
            match parse_kit_manifest(sealed.as_bytes()) {
                Err(e) => p.push(format!("kit.toml: {e}")),
                Ok(m) => {
                    if let Err(e) = pnk::probe_kit_bytes(&zip, &TrustPolicy::default(), None) {
                        p.push(format!("the .pnk does not open: {e}"));
                    }
                    // The app reads a word it does not know; a kit is written with the ones there are.
                    p.extend(unknown_words(sealed.as_bytes(), files.iter().find(|(f, _)| f == "compat.toml").map(|(_, b)| b.as_slice())));
                    p.extend(capability_problems(&m.capabilities, &files));
                    for b in m.builds.values().filter(|b| reports::only_from_reports(b.status)) {
                        p.push(format!(
                            "kit.toml: {} is {:?}, which only {} can say: write supported, experimental or untested (peanuts-docs/creators/how-far-tested.md)",
                            b.version,
                            b.status.as_str(),
                            reports::FILE
                        ));
                    }
                    p.extend(reports::problems(&dir, &m.version, &m.build_order, &pnk_keys::today_utc()));
                }
            }
            if let Some(entry) = index.and_then(|i| i.kits.get(id)) {
                if entry.version == kit.version && entry.payload_sha256 != payload_digest(&sealed) {
                    p.push(format!(
                        "the kit changed but its version is still {} as released: add a version to NOTES.tsv and kit.toml",
                        kit.version
                    ));
                }
            }
        }
        Err(e) => p.push(e),
    }
    p
}

/// Every .pnk in `dist` opens at the Official tier with the root keys of `root_keys` (a pnk-keys root_keys.toml), today (UTC):
/// what a phone with those keys concludes. A release checks this before anything is uploaded.
pub fn verify_signed(dist: &Path, root_keys: &Path) -> Res<bool> {
    let text = fs::read(root_keys).map_err(|e| format!("{}: {e}", root_keys.display()))?;
    let roots = pnk_format::parse_root_keys_bytes(&text).map_err(|e| format!("{}: {e}", root_keys.display()))?;
    let today = crate::feed::now_rfc3339()[..10].to_string();
    let mut policy = TrustPolicy::default();
    (policy.root_keys, policy.now_utc_date) = (roots, Some(today));
    let (mut good, mut bad) = (0, 0);
    let mut names: Vec<_> = fs::read_dir(dist).map_err(|e| format!("{}: {e}", dist.display()))?.filter_map(|e| e.ok()).map(|e| e.path()).collect();
    names.sort();
    for p in names.iter().filter(|p| p.extension().is_some_and(|x| x == "pnk")) {
        let bytes = fs::read(p).map_err(|e| format!("{}: {e}", p.display()))?;
        match pnk::probe_kit_bytes(&bytes, &policy, None) {
            Ok(r) if r.tier_level == 0 => good += 1,
            Ok(r) => {
                bad += 1;
                println!("{}: opens as {} ({}), not Official", p.display(), r.tier, r.signature_state);
            }
            Err(e) => {
                bad += 1;
                println!("{}: {e}", p.display());
            }
        }
    }
    println!("{good} kits open as Official, {bad} do not");
    Ok(bad == 0 && good > 0)
}

/// profile/runtime.toml as pnk-profile converts a game.tsv.
pub fn runtime_of(id: &str, game_tsv: &[u8]) -> Res<String> {
    let c = pnk_profile::convert_game_tsv(id, game_tsv).map_err(|e| format!("profile/game.tsv does not convert: {e}"))?;
    pnk_profile::serialize_runtime_toml(&c.runtime).map_err(|e| format!("profile/runtime.toml: {e}"))
}

/// Writes each kit's profile/runtime.toml from its profile/game.tsv.
pub fn write_runtime(repo: &Path, ids: &[String]) -> Res<bool> {
    let mut ok = true;
    for id in ids {
        let dir = repo.join("kits").join(id).join("profile");
        let tsv = fs::read(dir.join("game.tsv")).map_err(|e| format!("{id}/profile/game.tsv: {e}"))?;
        match runtime_of(id, &tsv) {
            Ok(rt) => {
                fs::write(dir.join("runtime.toml"), rt).map_err(|e| e.to_string())?;
                println!("{id}\tprofile/runtime.toml written");
            }
            Err(e) => {
                ok = false;
                println!("{id}: {e}");
            }
        }
    }
    Ok(ok)
}

/// A digest of the sealed kit.toml, which names every module's digest: the same for the same files, signed or not.
pub fn payload_digest(sealed_toml: &str) -> String {
    sha256_hex(sealed_toml.as_bytes())
}

pub fn check_all(repo: &Path, ids: &[String], index: Option<&Index>) -> Res<bool> {
    let lock = CoreLock::read(repo)?;
    let mut bad = BTreeMap::new();
    for id in ids {
        let p = check(repo, id, &lock, index);
        if !p.is_empty() {
            bad.insert(id.clone(), p);
        }
    }
    for (id, problems) in &bad {
        for problem in problems {
            println!("{id}: {problem}");
        }
    }
    println!("{} of {} kits good", ids.len() - bad.len(), ids.len());
    Ok(bad.is_empty())
}

fn mib(n: usize) -> String {
    format!("{:.1}", n as f64 / 1048576.0)
}

#[cfg(test)]
mod tests {
    use super::*;

    fn kit(text: &str) -> KitToml {
        KitToml { text: text.into(), title_id: String::new(), name: String::new(), version: String::new(), abi: toml::Table::new() }
    }

    #[test]
    fn modules_come_from_the_files_only() {
        let files = vec![("profile/game.tsv".to_string(), b"name\tX\n".to_vec()), ("shaders/base/a.tsv".to_string(), b"1\n".to_vec())];
        let sealed = sealed_toml(&kit("format = \"pnk/1\"\n"), &files).unwrap();
        assert!(sealed.contains("[modules]\nprofile = { sha256 = \"") && sealed.contains("impact = \"code\""));
        assert!(sealed.contains("shaders = { sha256 = \"") && sealed.contains("impact = \"shaders\""));
        assert_eq!(sealed, sealed_toml(&kit("format = \"pnk/1\"\n"), &files).unwrap());
        assert!(sealed_toml(&kit("format = \"pnk/1\"\n[modules]\n"), &files).is_err());
    }

    #[test]
    fn title_ids_are_sixteen_upper_hex() {
        assert!(is_title_id("0100152000022000") && !is_title_id("0100152000022000a") && !is_title_id("0100152000022o00"));
    }

    #[test]
    fn a_kit_names_what_it_needs_and_min_app_follows() {
        let features = parse_features("# c\nkit.options\t0.2.3\toption\tx\nfix.a\t0.2.4\t\tx\nkey.b\t0.3.0\tb\tx\n").unwrap();
        let check = |needs: &[&str], app: &str, keys: &[&str]| {
            let needs: Vec<String> = needs.iter().map(|n| n.to_string()).collect();
            needs_problems(&needs, app, &keys.iter().copied().collect(), &features, "0.2.3")
        };
        assert!(check(&[], "0.2.3", &["option", "name"]).is_empty());
        assert!(check(&["fix.a"], "0.2.4", &[]).is_empty());
        assert!(check(&["key.b", "fix.a"], "0.3.0", &["b"]).is_empty());
        assert!(check(&[], "0.2.4", &[])[0].contains("min_app must be \"0.2.3\""));
        assert!(check(&["fix.a"], "0.2.3", &[])[0].contains("min_app must be \"0.2.4\""));
        assert!(check(&[], "0.2.3", &["b"])[0].contains("must name \"key.b\""));
        assert!(check(&["fix.z"], "0.2.3", &[])[0].contains("does not list"));
        assert!(parse_features("Fix A\t0.2.4\t\tx\n").is_err() && parse_features("fix.a\t0.2.4\tx\n").is_err());
    }

    #[test]
    fn catalog_features_cover_0_3_0_gates() {
        let features = parse_features(include_str!("../../../catalog/features.tsv")).unwrap();
        let names: Vec<&str> = features.iter().map(|f| f.name.as_str()).collect();
        assert_eq!(
            names,
            [
                "kit.options",
                "kit.recommend",
                "nvn2.mesh",
                "nvn2.dlss",
                "kit.code_word",
                "kit.ram_saver",
                "arch.arm32",
                "hid.vibration-session",
                "friends.play-history-key",
                "rewriter.jump-masked-tbnz",
                "movies.eos-last-time",
                "kit.guest_vulkan",
            ]
        );
        let check = |needs: &[&str], app: &str, keys: &[&str], baseline: i64| {
            let needs: Vec<String> = needs.iter().map(|n| n.to_string()).collect();
            needs_and_baseline_problems(&needs, app, &keys.iter().copied().collect(), &features, "0.2.3", baseline)
        };
        assert!(check(&[], "0.2.3", &["option", "option_group", "option_patch", "recommend", "name"], 3).is_empty());
        assert!(check(&["kit.options"], "0.2.3", &["option"], 0)[0].contains("omit base features from needs"));
        assert!(check(&[], "0.2.3", &[], 4)[0].contains("min_app must be \"0.3.0\""));
        assert!(check(&[], "0.3.0", &[], 4).is_empty());
        assert!(check(&[], "0.2.3", &["ram_saver"], 0)[0].contains("must name \"kit.ram_saver\""));
        assert!(check(&["kit.ram_saver"], "0.3.0", &["ram_saver"], 0).is_empty());
        assert!(check(&["nvn2.mesh"], "0.3.0", &[], 0).is_empty());
        assert!(check(&["nvn2.dlss"], "0.3.0", &[], 0).is_empty());
        assert!(check(&["nvn2.mesh", "nvn2.dlss"], "0.3.0", &[], 0).is_empty());
        assert!(check(&["nvn2.mesh"], "0.2.3", &[], 0)[0].contains("min_app must be \"0.3.0\""));
        assert!(check(&[], "0.2.3", &["code_word"], 0)[0].contains("must name \"kit.code_word\""));
        assert!(check(&["kit.code_word"], "0.3.0", &["code_word"], 0).is_empty());
        assert!(check(&["kit.code_word"], "0.2.3", &["code_word"], 0)[0].contains("min_app must be \"0.3.0\""));
        for gate in ["arch.arm32", "hid.vibration-session", "friends.play-history-key", "rewriter.jump-masked-tbnz", "movies.eos-last-time"] {
            assert!(check(&[gate], "0.3.0", &[], 0).is_empty(), "{gate}");
            assert!(check(&[gate], "0.2.3", &[], 0)[0].contains("min_app must be \"0.3.0\""), "{gate}");
        }
    }

    #[test]
    fn capabilities_match_archive_modules() {
        let rt_only = vec![("profile/runtime.toml".to_string(), b"format = \"pnk-runtime/1\"\n".to_vec())];
        let mut caps = pnk_format::Capabilities::default();
        caps.runtime_tuning = true;
        assert!(capability_problems(&caps, &rt_only).is_empty());

        let with_display = vec![
            ("profile/runtime.toml".to_string(), b"format = \"pnk-runtime/1\"\n".to_vec()),
            ("display/fill.toml".to_string(), b"x = 1\n".to_vec()),
        ];
        assert!(capability_problems(&caps, &with_display)[0].contains("native_screen_fill must be true"));
        caps.native_screen_fill = true;
        assert!(capability_problems(&caps, &with_display).is_empty());
        assert!(capability_problems(&caps, &rt_only)[0].contains("native_screen_fill is true but display/ is absent"));

        caps.native_screen_fill = false;
        caps.raw_code_cuts = true;
        assert!(capability_problems(&caps, &rt_only)[0].contains("raw_code_cuts is true"));
    }
}
