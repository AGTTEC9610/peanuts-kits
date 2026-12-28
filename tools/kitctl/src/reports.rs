// SPDX-License-Identifier: GPL-3.0-only
// Copyright (C) 2026 davdxpx

//! `tests.toml` of a kit folder: who played the game with it, on what, and how far it went (peanuts-docs/creators/how-far-tested.md).
//! It is no part of the .pnk, so a new report needs no new kit version. A release works the feed's `builds` out of it.

use std::fs;
use std::path::Path;

use pnk::{DRIVER_KINDS, KitBuild, driver_kind, gpu_name};
use pnk_format::{BuildStatus, CompatStatus, DeviceReport, is_valid_utc_date, parse_kit_manifest, parse_test_reports};

use crate::Res;
use crate::notes::{newer, semver};

pub const FILE: &str = "tests.toml";
/// What a report can say. Another key is a slip of the pen the reader would pass over.
const KEYS: [&str; 12] = [
    "device", "gpu", "driver", "game_version", "kit_version", "app_version", "status", "minutes", "tested_on", "log", "by", "notes",
];

/// The reports of a kit folder; `None` when it has no tests.toml.
pub fn read(dir: &Path) -> Res<Option<Vec<DeviceReport>>> {
    let path = dir.join(FILE);
    if !path.is_file() {
        return Ok(None);
    }
    let bytes = fs::read(&path).map_err(|e| format!("{FILE}: {e}"))?;
    parse_test_reports(&bytes).map(Some).map_err(|e| format!("{FILE}: {e}"))
}

/// How far each of `builds` was tried with a kit of `kit_version`: by its reports when it has a tests.toml, else as kit.toml says.
pub fn rate(reports: Option<&[DeviceReport]>, kit_version: &str, builds: &[KitBuild]) -> Vec<KitBuild> {
    match reports {
        Some(r) => builds.iter().map(|b| KitBuild::from_reports(&b.version, kit_version, r)).collect(),
        None => builds.to_vec(),
    }
}

fn problem(r: &DeviceReport, kit_version: &str, versions: &[String], today: &str) -> Vec<String> {
    let mut p = Vec::new();
    let mut say = |t: String| p.push(t);
    let has_notes = r.notes.as_deref().is_some_and(|n| !n.trim().is_empty());
    if !versions.contains(&r.game_version) {
        say(format!("game_version {:?} is none of kit.toml's: {}", r.game_version, versions.join(", ")));
    }
    if r.status == CompatStatus::Unknown {
        say("status is perfect, playable, ingame, menus, boots or broken".into());
    }
    if r.status == CompatStatus::Broken && !has_notes {
        say("a broken game needs notes: what goes wrong".into());
    }
    if let Some(gpu) = &r.gpu {
        let want = gpu_name(gpu).model;
        if *gpu != want {
            say(format!("gpu is {gpu:?}, write {want:?}"));
        }
    }
    if let Some(d) = &r.driver
        && driver_kind(d) == "other"
    {
        let kinds = DRIVER_KINDS.iter().filter(|k| **k != "other").copied().collect::<Vec<_>>().join(", ");
        say(format!("driver {d:?} does not say what it is: begin with one of {kinds}, such as \"Turnip 27.0.0-R2\""));
    }
    // An old run may lack these. Then its notes say where it is written down.
    let lacks: Vec<&str> =
        [("gpu", r.gpu.is_none()), ("driver", r.driver.is_none()), ("tested_on", r.tested_on.is_none())].iter().filter(|x| x.1).map(|x| x.0).collect();
    if !lacks.is_empty() && !has_notes {
        say(format!("{} missing: a report has them, or notes that say where an old run is written down", lacks.join(", ")));
    }
    if let Some(d) = &r.tested_on
        && (!is_valid_utc_date(d) || d.as_str() > today)
    {
        say(format!("tested_on {d:?} is no day up to today, as in \"2026-12-24\""));
    }
    if let Some(v) = &r.kit_version
        && (!semver(v) || newer(v, kit_version))
    {
        say(format!("kit_version {v:?} is no version of this kit up to {kit_version}"));
    }
    if let Some(l) = r.log.as_deref().filter(|l| !l.is_empty())
        && (!l.starts_with("https://") || l.contains(char::is_whitespace))
    {
        say(format!("log {l:?} is no https:// address"));
    }
    p
}

/// Every problem of a kit folder's tests.toml, by the report's place in the file.
pub fn problems(dir: &Path, kit_version: &str, versions: &[String], today: &str) -> Vec<String> {
    let reports = match read(dir) {
        Ok(None) => return Vec::new(),
        Ok(Some(r)) => r,
        Err(e) => return vec![e],
    };
    let mut p = Vec::new();
    let doc: toml::Table = fs::read_to_string(dir.join(FILE)).ok().and_then(|t| t.parse().ok()).unwrap_or_default();
    for k in doc.keys().filter(|k| !["format", "device_reports"].contains(&k.as_str())) {
        p.push(format!("{FILE}: {k} is not part of it"));
    }
    let rows = doc.get("device_reports").and_then(|v| v.as_array()).cloned().unwrap_or_default();
    for (i, (r, row)) in reports.iter().zip(&rows).enumerate() {
        let odd = row.as_table().into_iter().flat_map(|t| t.keys()).filter(|k| !KEYS.contains(&k.as_str()));
        let odd = odd.map(|k| format!("{k} is no key of a report"));
        p.extend(odd.chain(problem(r, kit_version, versions, today)).map(|t| format!("{FILE}: report {} ({}): {t}", i + 1, r.device)));
    }
    p
}

/// Prints how far each game version of every kit was tried: title ID, version, status, and each GPU with its driver and status.
pub fn print_all(repo: &Path, ids: &[String]) -> Res<bool> {
    for id in ids {
        let dir = repo.join("kits").join(id);
        let kit = crate::kit::KitToml::read(&dir)?;
        let files = crate::kit::payload(&dir)?;
        let m = parse_kit_manifest(crate::kit::sealed_toml(&kit, &files)?.as_bytes()).map_err(|e| format!("{id}: {e}"))?;
        for b in rate(read(&dir).map_err(|e| format!("{id}: {e}"))?.as_deref(), &m.version, &KitBuild::of(&m)) {
            let gpus: Vec<_> = b.gpus.iter().map(|g| format!("{} {}: {}", g.gpu, g.driver, g.status.as_str())).collect();
            println!("{id}\t{}\t{}\t{}", b.version, b.status.as_str(), gpus.join(", "));
        }
    }
    Ok(true)
}

/// `verified` and `broken` come out of reports. kit.toml, which goes with the kit from file to file, does not say them by itself.
pub fn only_from_reports(status: BuildStatus) -> bool {
    matches!(status, BuildStatus::Verified | BuildStatus::Broken)
}

#[cfg(test)]
mod tests {
    use super::*;

    fn said(rows: &str) -> Vec<String> {
        let dir = std::env::temp_dir().join(format!("kitctl-tests-{}-{}", std::process::id(), rows.len()));
        fs::create_dir_all(&dir).unwrap();
        fs::write(dir.join(FILE), format!("format = \"pnk-tests/1\"\n{rows}")).unwrap();
        let p = problems(&dir, "1.2.0", &["1.0".into()], "2026-12-24");
        fs::remove_dir_all(&dir).unwrap();
        p
    }

    const GOOD: &str = "[[device_reports]]\ndevice = \"AYN Thor\"\ngpu = \"Adreno 740\"\ndriver = \"Turnip 27.0.0-R2\"\ngame_version = \"1.0\"\n\
        kit_version = \"1.2.0\"\napp_version = \"0.2.3\"\nstatus = \"playable\"\nminutes = 25\ntested_on = \"2026-12-24\"\nlog = \"https://example.com/a.log\"\n\
        by = \"someone\"\nnotes = \"Fine.\"\n";

    #[test]
    fn a_report_is_checked_and_the_right_word_named() {
        assert!(said("").is_empty() && said(GOOD).is_empty());
        for (from, to, hint) in [
            ("\"Adreno 740\"", "\"Adreno (TM) 740\"", "write \"Adreno 740\""),
            ("\"Turnip 27.0.0-R2\"", "\"T30\"", "begin with one of turnip"),
            ("\"1.0\"", "\"1.1\"", "none of kit.toml's: 1.0"),
            ("\"playable\"", "\"great\"", "status is perfect"),
            ("\"2026-12-24\"", "\"2026-12-25\"", "no day up to today"),
            ("\"1.2.0\"", "\"1.3.0\"", "no version of this kit"),
            ("https://", "http://", "no https:// address"),
            ("minutes", "minuets", "minuets is no key"),
        ] {
            let p = said(&GOOD.replacen(from, to, 1));
            assert!(p.len() == 1 && p[0].contains(hint) && p[0].contains("report 1 (AYN Thor)"), "{to}: {p:?}");
        }
        assert!(said("[overall]\nstatus = \"playable\"\n")[0].contains("overall is not part of it"));
    }

    #[test]
    fn an_old_run_may_lack_what_nobody_wrote_down() {
        let row = "[[device_reports]]\ndevice = \"AYN Thor\"\ngame_version = \"1.0\"\nstatus = \"ingame\"\n";
        assert!(said(row)[0].contains("gpu, driver, tested_on missing"));
        assert!(said(&format!("{row}notes = \"From the README.\"\n")).is_empty());
        let broken = GOOD.replace("playable", "broken").replace("notes = \"Fine.\"\n", "");
        assert!(said(&broken)[0].contains("what goes wrong"));
    }
}
