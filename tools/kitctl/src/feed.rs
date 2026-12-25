// SPDX-License-Identifier: GPL-3.0-only
// Copyright (C) 2026 davdxpx

//! A release: `feed.json` (what the app reads, pnk-crates' `PnkFeedManifest`), its signature, `index.json` (this
//! repository's record of every kit: file, size, digests, release tag) and `upload.txt` (the kits this release adds).
//!
//! Releases are rolling. Each one lists every kit, but uploads only the kits whose version is new; an unchanged kit's
//! entry keeps the address of the release that first carried it, and so does an earlier version that stays listed for apps that
//! cannot use the newest: a published release is never deleted. The app always reads the latest release's feed.

use std::collections::BTreeMap;
use std::fs;
use std::path::Path;
use std::time::{SystemTime, UNIX_EPOCH};

use ed25519_dalek::{Signer as _, SigningKey};
use pnk::{ChangeLine, KitBuild, KitChanges, OlderKit, PnkFeedEntry, PnkFeedManifest};
use pnk_format::{open_container, parse_kit_manifest, sha256_hex};
use serde_json::{Value, json};

use crate::Res;
use crate::kit::payload_digest;
use crate::notes::Notes;

pub const REPOSITORY: &str = "https://github.com/davdxpx/peanuts-kits";

pub struct IndexEntry {
    pub name: String,
    pub version: String,
    pub file: String,
    pub url: String,
    pub size: u64,
    pub sha256: String,
    pub payload_sha256: String,
    pub tag: String,
    pub min_app: String,
    pub core_api: u32,
    pub engine_baseline: u32,
    pub needs: Vec<String>,
    /// The game versions and kit.toml's own word on each; the feed has what tests.toml says. None in an index from before the field.
    pub builds: Option<Vec<KitBuild>>,
    /// Earlier versions, newest first: for apps that cannot use this one, and for a player who wants one back.
    pub older: Vec<OlderKit>,
}

/// How many versions of a kit the feed says the changes of.
const CHANGES: usize = 5;
/// How many earlier versions a player can go back to; more stay when an app needs them.
const BACK: usize = 3;

/// The versions before `now` that stay in the feed: the last BACK ones, and each that is the newest for some app, one that lacks a
/// feature every later version needs, or knows no baseline as high as theirs.
fn older_versions(now: &IndexEntry, before: &IndexEntry) -> Vec<OlderKit> {
    let mut last = OlderKit::default();
    last.kit_version = before.version.clone();
    last.engine_baseline = before.engine_baseline;
    last.core_api = before.core_api;
    last.sha256 = before.sha256.clone();
    last.download_url = before.url.clone();
    last.min_app_version = Some(before.min_app.clone());
    last.size = Some(before.size);
    last.needs = Some(before.needs.clone());
    last.builds = before.builds.clone();
    let mut later = vec![(now.needs.clone(), now.engine_baseline)];
    let mut out = Vec::new();
    for (i, o) in std::iter::once(last).chain(before.older.iter().cloned()).enumerate() {
        let needs = o.needs.clone().unwrap_or_default();
        if i < BACK || !later.iter().any(|(n, b)| *b <= o.engine_baseline && n.iter().all(|f| needs.contains(f))) {
            later.push((needs, o.engine_baseline));
            out.push(o);
        }
    }
    out
}

fn changes(repo: &Path, id: &str) -> Res<Vec<KitChanges>> {
    let notes = Notes::read(&repo.join("kits").join(id).join("NOTES.tsv")).map_err(|e| format!("{id}: {e}"))?;
    let line = |r: &crate::notes::Row| {
        let mut l = ChangeLine::default();
        (l.kind, l.text, l.authors) = (r.kind.clone(), r.text.clone(), r.authors.clone());
        l
    };
    Ok(notes
        .versions
        .iter()
        .take(CHANGES)
        .map(|v| {
            let mut c = KitChanges::default();
            (c.version, c.date, c.lines) = (v.version.clone(), v.date.clone(), v.rows.iter().map(line).collect());
            c
        })
        .collect())
}

pub struct Index {
    pub tag: String,
    pub kits: BTreeMap<String, IndexEntry>,
}

pub fn read_index(path: &Path) -> Res<Index> {
    let text = fs::read_to_string(path).map_err(|e| format!("{}: {e}", path.display()))?;
    let v: Value = serde_json::from_str(&text).map_err(|e| format!("{}: {e}", path.display()))?;
    let s = |o: &Value, k: &str| o.get(k).and_then(Value::as_str).unwrap_or("").to_string();
    let n = |o: &Value, k: &str| o.get(k).and_then(Value::as_u64).unwrap_or(0);
    let mut kits = BTreeMap::new();
    for (id, e) in v.get("kits").and_then(Value::as_object).ok_or("index.json: no kits object")? {
        kits.insert(
            id.clone(),
            IndexEntry {
                name: s(e, "name"),
                version: s(e, "version"),
                file: s(e, "file"),
                url: s(e, "url"),
                size: n(e, "size"),
                sha256: s(e, "sha256"),
                payload_sha256: s(e, "payload_sha256"),
                tag: s(e, "tag"),
                min_app: s(e, "min_app"),
                core_api: n(e, "core_api") as u32,
                engine_baseline: n(e, "engine_baseline") as u32,
                needs: e.get("needs").map(|v| serde_json::from_value(v.clone())).transpose().map_err(|e| format!("index.json: {id}: {e}"))?.unwrap_or_default(),
                builds: e.get("builds").map(|v| serde_json::from_value(v.clone())).transpose().map_err(|e| format!("index.json: {id}: {e}"))?,
                older: e.get("older").map(|v| serde_json::from_value(v.clone())).transpose().map_err(|e| format!("index.json: {id}: {e}"))?.unwrap_or_default(),
            },
        );
    }
    Ok(Index { tag: s(&v, "tag"), kits })
}

fn index_json(idx: &Index, generated_at: &str) -> String {
    let kits: serde_json::Map<String, Value> = idx
        .kits
        .iter()
        .map(|(id, e)| {
            (
                id.clone(),
                json!({
                    "name": e.name, "version": e.version, "file": e.file, "url": e.url, "size": e.size,
                    "sha256": e.sha256, "payload_sha256": e.payload_sha256, "tag": e.tag, "min_app": e.min_app,
                    "core_api": e.core_api, "engine_baseline": e.engine_baseline, "needs": e.needs, "builds": e.builds,
                    "older": e.older,
                }),
            )
        })
        .collect();
    let doc = json!({ "format": "peanuts-kits-index/1", "tag": idx.tag, "generated_at": generated_at, "kits": kits });
    serde_json::to_string_pretty(&doc).unwrap() + "\n"
}

fn unix_seconds() -> u64 {
    SystemTime::now().duration_since(UNIX_EPOCH).map(|d| d.as_secs()).unwrap_or(0)
}

/// UTC now as RFC 3339 (`2026-12-18T14:05:09Z`).
pub fn now_rfc3339() -> String {
    let secs = unix_seconds() as i64;
    let (days, rest) = (secs.div_euclid(86400), secs.rem_euclid(86400));
    format!("{}T{:02}:{:02}:{:02}Z", pnk_keys::days_to_date(days), rest / 3600, rest / 60 % 60, rest % 60)
}

pub fn write_release(repo: &Path, dist: &Path, tag: &str, out: &Path, previous: Option<&Path>, channel: &str) -> Res<bool> {
    let before = previous.map(read_index).transpose()?;
    let base = std::env::var("KITCTL_RELEASE_BASE").unwrap_or_else(|_| format!("{REPOSITORY}/releases/download"));
    let mut idx = Index { tag: tag.to_string(), kits: BTreeMap::new() };
    let mut upload = Vec::new();
    let mut names: Vec<_> = fs::read_dir(dist)
        .map_err(|e| format!("{}: {e}", dist.display()))?
        .filter_map(|e| e.ok().map(|e| e.file_name().to_string_lossy().into_owned()))
        .filter(|n| n.ends_with(".pnk"))
        .collect();
    names.sort();
    for file in names {
        let bytes = fs::read(dist.join(&file)).map_err(|e| format!("{file}: {e}"))?;
        let c = open_container(&bytes).map_err(|e| format!("{file}: {e}"))?;
        let m = parse_kit_manifest(c.kit_toml()).map_err(|e| format!("{file}: {e}"))?;
        let payload = payload_digest(std::str::from_utf8(c.kit_toml()).map_err(|e| format!("{file}: {e}"))?);
        if c.kit_sig().is_none() {
            return Err(format!("{file}: unsigned; a release carries signed kits only (kitctl pack --key)"));
        }
        let mut e = IndexEntry {
            name: m.name.clone(),
            version: m.version.clone(),
            file: file.clone(),
            url: format!("{base}/{tag}/{file}"),
            size: bytes.len() as u64,
            sha256: sha256_hex(&bytes),
            payload_sha256: payload,
            tag: tag.to_string(),
            min_app: m.abi.min_app.clone(),
            core_api: m.abi.core_api,
            engine_baseline: m.abi.engine_baseline,
            needs: m.abi.needs.clone(),
            builds: Some(KitBuild::of(&m)),
            older: Vec::new(),
        };
        match before.as_ref().and_then(|b| b.kits.get(&m.title_id)) {
            Some(old) if old.version == e.version => {
                if old.payload_sha256 != e.payload_sha256 {
                    return Err(format!("{file}: changed since {} but still version {}", old.tag, e.version));
                }
                // The same kit as released: keep that release's file and address (a new signature would change its bytes).
                (e.url, e.size, e.sha256, e.tag, e.file) =
                    (old.url.clone(), old.size, old.sha256.clone(), old.tag.clone(), old.file.clone());
                e.older = old.older.clone();
            }
            Some(old) if !crate::notes::newer(&e.version, &old.version) => {
                return Err(format!("{file}: version {} is not newer than the released {}", e.version, old.version));
            }
            old => {
                e.older = old.map(|o| older_versions(&e, o)).unwrap_or_default();
                upload.push(file.clone())
            }
        }
        idx.kits.insert(m.title_id.clone(), e);
    }
    let generated_at = now_rfc3339();
    let entry = |(id, e): (&String, &IndexEntry)| {
        let mut k = PnkFeedEntry::default();
        k.title_id = id.clone();
        k.name = e.name.clone();
        k.kit_version = e.version.clone();
        k.tier = "official".into();
        k.engine_baseline = e.engine_baseline;
        k.core_api = e.core_api;
        k.sha256 = e.sha256.clone();
        k.download_url = e.url.clone();
        k.min_app_version = Some(e.min_app.clone());
        k.size = Some(e.size);
        k.needs = Some(e.needs.clone());
        // Reports come in without a new kit version, so every version's builds are rated anew.
        let reports = crate::reports::read(&repo.join("kits").join(id)).map_err(|e| format!("{id}: {e}"))?;
        let rated = |version: &str, b: &Option<Vec<KitBuild>>| b.as_ref().map(|b| crate::reports::rate(reports.as_deref(), version, b));
        k.builds = rated(&e.version, &e.builds);
        k.older = e.older.clone();
        for o in &mut k.older {
            o.builds = rated(&o.kit_version, &o.builds);
        }
        k.changes = changes(repo, id)?;
        Ok(k)
    };
    // The seconds of the clock grow with every release, so an app can refuse a feed older than the one it has.
    let feed = PnkFeedManifest::new(channel, &generated_at, unix_seconds(), idx.kits.iter().map(entry).collect::<Res<_>>()?);
    fs::create_dir_all(out).map_err(|e| format!("{}: {e}", out.display()))?;
    let feed_text = serde_json::to_string_pretty(&feed).map_err(|e| e.to_string())? + "\n";
    fs::write(out.join("feed.json"), feed_text).map_err(|e| e.to_string())?;
    fs::write(out.join("index.json"), index_json(&idx, &generated_at)).map_err(|e| e.to_string())?;
    fs::write(out.join("upload.txt"), upload.iter().map(|f| format!("{f}\n")).collect::<String>()).map_err(|e| e.to_string())?;
    let gone: Vec<_> = before.iter().flat_map(|b| b.kits.keys()).filter(|id| !idx.kits.contains_key(*id)).collect();
    println!("{} kits, {} new or updated to upload, {} gone since the previous release {:?}", idx.kits.len(), upload.len(), gone.len(), gone);
    Ok(true)
}

/// Signs feed.json's exact bytes with the release key; the app checks them with pnk-crates' verify_feed_signature.
pub fn sign_feed(feed: &Path, key_file: &Path) -> Res<bool> {
    let text = fs::read_to_string(key_file).map_err(|e| format!("{}: {e}", key_file.display()))?;
    let key = pnk_keys::KeyFile::parse(&text)?;
    let seed = key.unseal(&crate::kit::passphrase(&key.name)?)?;
    let bytes = fs::read(feed).map_err(|e| format!("{}: {e}", feed.display()))?;
    let sk = SigningKey::from_bytes(&seed);
    let sig = hex::encode(sk.sign(&bytes).to_bytes());
    pnk::verify_feed_signature(&bytes, &sig, &hex::encode(sk.verifying_key().to_bytes()))?;
    let out = format!("{}.sig", feed.display());
    fs::write(&out, format!("{sig}\n")).map_err(|e| format!("{out}: {e}"))?;
    println!("{out}: signed by {}", key.key_id);
    Ok(true)
}

#[cfg(test)]
mod tests {
    use super::*;

    fn entry(version: &str, needs: &[&str], baseline: u32, older: Vec<OlderKit>) -> IndexEntry {
        IndexEntry {
            name: "Odyssey".into(),
            version: version.into(),
            file: String::new(),
            url: format!("https://kits.example/{version}.pnk"),
            size: 1,
            sha256: "a".repeat(64),
            payload_sha256: String::new(),
            tag: String::new(),
            min_app: "0.2.3".into(),
            core_api: 2,
            engine_baseline: baseline,
            needs: needs.iter().map(|n| n.to_string()).collect(),
            builds: Some(vec![KitBuild::new("1.4.1", pnk_format::BuildStatus::Supported)]),
            older,
        }
    }

    fn versions(list: &[OlderKit]) -> Vec<&str> {
        list.iter().map(|o| o.kit_version.as_str()).collect()
    }

    #[test]
    fn the_last_versions_stay_and_older_ones_only_for_apps_without_a_newer_one() {
        // Six versions with the same needs: the last three can be had again, no more.
        let mut now = entry("1.0.0", &[], 0, vec![]);
        for i in 1..=5 {
            let next = entry(&format!("1.{i}.0"), &[], 0, vec![]);
            now = IndexEntry { older: older_versions(&next, &now), ..next };
        }
        assert_eq!(versions(&now.older), ["1.4.0", "1.3.0", "1.2.0"]);
        // From 2.0.0 on a feature is needed: 1.5.0 stays however many follow, for the apps without it.
        for i in 0..=5 {
            let next = entry(&format!("2.{i}.0"), &["fix.a"], 0, vec![]);
            now = IndexEntry { older: older_versions(&next, &now), ..next };
        }
        assert_eq!(versions(&now.older), ["2.4.0", "2.3.0", "2.2.0", "1.5.0"]);
        // A higher baseline is a need as well; one the later versions no longer have is none.
        for i in 0..=4 {
            let next = entry(&format!("3.{i}.0"), &[], 3, vec![]);
            now = IndexEntry { older: older_versions(&next, &now), ..next };
        }
        assert_eq!(versions(&now.older), ["3.3.0", "3.2.0", "3.1.0", "2.5.0", "1.5.0"]);
        let next = entry("4.0.0", &[], 0, vec![]);
        assert_eq!(versions(&older_versions(&next, &now)), ["3.4.0", "3.3.0", "3.2.0"]);
    }

    #[test]
    fn an_earlier_version_keeps_how_far_it_was_played_and_the_index_remembers_it() {
        let (before, now) = (entry("1.0.0", &[], 0, vec![]), entry("1.1.0", &[], 0, vec![]));
        assert_eq!(older_versions(&now, &before)[0].builds, before.builds);
        let dir = std::env::temp_dir().join(format!("kitctl-index-{}", std::process::id()));
        fs::create_dir_all(&dir).unwrap();
        let path = dir.join("index.json");
        let builds = before.builds.clone();
        let text = index_json(&Index { tag: "t".into(), kits: BTreeMap::from([("0100000000010000".to_string(), before)]) }, "2026-12-24T00:00:00Z");
        fs::write(&path, &text).unwrap();
        assert_eq!(read_index(&path).unwrap().kits["0100000000010000"].builds, builds);
        // The index of a release from before the field.
        let mut old: Value = serde_json::from_str(&text).unwrap();
        old["kits"]["0100000000010000"].as_object_mut().unwrap().remove("builds");
        fs::write(&path, old.to_string()).unwrap();
        assert_eq!(read_index(&path).unwrap().kits["0100000000010000"].builds, None);
        fs::remove_dir_all(&dir).unwrap();
    }
}
