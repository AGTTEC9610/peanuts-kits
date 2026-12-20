// SPDX-License-Identifier: GPL-3.0-only
// Copyright (C) 2026 davdxpx

//! A release: `feed.json` (what the app reads, pnk-crates' `PnkFeedManifest`), its signature, `index.json` (this
//! repository's record of every kit: file, size, digests, release tag) and `upload.txt` (the kits this release adds).
//!
//! Releases are rolling. Each one lists every kit, but uploads only the kits whose version is new; an unchanged kit's
//! entry keeps the address of the release that first carried it. The app always reads the latest release's feed.

use std::collections::BTreeMap;
use std::fs;
use std::path::Path;
use std::time::{SystemTime, UNIX_EPOCH};

use ed25519_dalek::{Signer as _, SigningKey};
use pnk::{PnkFeedEntry, PnkFeedManifest};
use pnk_format::{open_container, parse_kit_manifest, sha256_hex};
use serde_json::{Value, json};

use crate::Res;
use crate::kit::payload_digest;

pub const REPOSITORY: &str = "https://github.com/davdxpx/peanuts-kits";
pub const FEED_VERSION: u32 = 1;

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
                    "core_api": e.core_api, "engine_baseline": e.engine_baseline,
                }),
            )
        })
        .collect();
    let doc = json!({ "format": "peanuts-kits-index/1", "tag": idx.tag, "generated_at": generated_at, "kits": kits });
    serde_json::to_string_pretty(&doc).unwrap() + "\n"
}

/// UTC now as RFC 3339 (`2026-12-18T14:05:09Z`).
pub fn now_rfc3339() -> String {
    let secs = SystemTime::now().duration_since(UNIX_EPOCH).map(|d| d.as_secs()).unwrap_or(0) as i64;
    let (days, rest) = (secs.div_euclid(86400), secs.rem_euclid(86400));
    format!("{}T{:02}:{:02}:{:02}Z", pnk_keys::days_to_date(days), rest / 3600, rest / 60 % 60, rest % 60)
}

pub fn write_release(dist: &Path, tag: &str, out: &Path, previous: Option<&Path>, channel: &str) -> Res<bool> {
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
        };
        match before.as_ref().and_then(|b| b.kits.get(&m.title_id)) {
            Some(old) if old.version == e.version => {
                if old.payload_sha256 != e.payload_sha256 {
                    return Err(format!("{file}: changed since {} but still version {}", old.tag, e.version));
                }
                // The same kit as released: keep that release's file and address (a new signature would change its bytes).
                (e.url, e.size, e.sha256, e.tag, e.file) =
                    (old.url.clone(), old.size, old.sha256.clone(), old.tag.clone(), old.file.clone());
            }
            Some(old) if !crate::notes::newer(&e.version, &old.version) => {
                return Err(format!("{file}: version {} is not newer than the released {}", e.version, old.version));
            }
            _ => upload.push(file.clone()),
        }
        idx.kits.insert(m.title_id.clone(), e);
    }
    let generated_at = now_rfc3339();
    let feed = PnkFeedManifest {
        version: FEED_VERSION,
        channel: channel.to_string(),
        generated_at: generated_at.clone(),
        kits: idx
            .kits
            .iter()
            .map(|(id, e)| PnkFeedEntry {
                title_id: id.clone(),
                name: e.name.clone(),
                kit_version: e.version.clone(),
                tier: "official".into(),
                engine_baseline: e.engine_baseline,
                core_api: e.core_api,
                sha256: e.sha256.clone(),
                download_url: e.url.clone(),
                min_app_version: Some(e.min_app.clone()),
                size: Some(e.size),
                notes: None,
            })
            .collect(),
    };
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
