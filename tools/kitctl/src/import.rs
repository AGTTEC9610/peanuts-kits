// SPDX-License-Identifier: GPL-3.0-only
// Copyright (C) 2026 davdxpx

//! From a Peanuts Native game profile (`games/<title ID>/` and its kit notes `kits/games/<title ID>.tsv`) to a kit
//! folder, and the proof that nothing was lost (`verify`).
//!
//! Where each profile file goes:
//! - `README.md` stays `README.md` (repository only);
//! - `vk_prewarm.bin` goes to `seeds/vk_prewarm.bin` (carried inside the `.pnk` archive);
//! - code (`*.py`), `vk_programs.bin`, `pc_build.tsv` and `mod_ports/` go to `extra/` (repository
//!   only: the app release and the PC builder take them, no kit carries them, as with the old build kits);
//! - the shader chain's tables (SHADER_TABLES) go to `shaders/base/`;
//! - everything else goes to `profile/`, sub-folders kept.
//!
//! `profile/runtime.toml` is new: pnk-profile's lossless conversion of game.tsv, which stays beside it.
//! The app's packer reads a kit by taking `profile/` and `shaders/base/` back into one folder, without runtime.toml.

use std::fs;
use std::path::Path;

use crate::Res;
use crate::kit::{CoreLock, EXTRA_FILES, is_title_id, walk};
use crate::notes::{HEAD, Notes};

/// The tables of the shader chain (the packer's dmsh_chain.INPUT_TABLES and the tables read beside them).
pub const SHADER_TABLES: [&str; 20] = [
    "shader_facts.tsv",
    "shader_facts_manual.tsv",
    "shader_map.tsv",
    "shader_map.tsv.conflicts.tsv",
    "shader_pairs.tsv",
    "shader_pairs_optional.tsv",
    "shader_files.tsv",
    "shader_optional.tsv",
    "shader_edits.bin",
    "shader_edits_optional.bin",
    "shader_first.tsv",
    "pso_pairs.tsv",
    "pso_pairs_optional.tsv",
    "pso_manifest.tsv",
    "bf_want.tsv",
    "geo_mesh.tsv",
    "dual_want.tsv",
    "vk_delta.tsv",
    "vk_capture.tsv",
    "gl_capture.tsv",
];

/// Where a profile file goes in the kit folder; None: nowhere (build output a checkout may hold).
pub fn place(rel: &str) -> Option<String> {
    let parts: Vec<&str> = rel.split('/').collect();
    if parts.iter().any(|p| ["__pycache__", ".DS_Store", "bin", "obj"].contains(p)) {
        return None;
    }
    Some(if rel == "README.md" {
        rel.to_string()
    } else if rel == "vk_prewarm.bin" {
        "seeds/vk_prewarm.bin".to_string()
    } else if rel.ends_with(".py") || EXTRA_FILES.contains(&rel) || rel.starts_with("mod_ports/") {
        format!("extra/{rel}")
    } else if SHADER_TABLES.contains(&rel) {
        format!("shaders/base/{rel}")
    } else {
        format!("profile/{rel}")
    })
}

fn game_ids(tree: &Path, only: &[String]) -> Res<Vec<String>> {
    if !only.is_empty() {
        return Ok(only.to_vec());
    }
    let mut ids = Vec::new();
    for e in fs::read_dir(tree.join("games")).map_err(|e| format!("{}/games: {e}", tree.display()))? {
        let name = e.map_err(|e| e.to_string())?.file_name().to_string_lossy().into_owned();
        if is_title_id(&name) && tree.join("games").join(&name).join("game.tsv").is_file() {
            ids.push(name);
        }
    }
    ids.sort();
    Ok(ids)
}

fn toml_str(s: &str) -> String {
    toml::Value::String(s.to_string()).to_string()
}

/// The game.tsv rows of one key, as their tab-separated columns after the key.
fn rows<'a>(game_tsv: &'a str, key: &str) -> Vec<Vec<&'a str>> {
    game_tsv
        .lines()
        .filter(|l| !l.starts_with('#'))
        .filter_map(|l| l.split_once('\t').filter(|(k, _)| *k == key).map(|(_, v)| v.split('\t').collect()))
        .collect()
}

fn engine_of(family: &str) -> &'static str {
    match family {
        "nintendo_sead" => "nintendo",
        "ue4" => "ue4",
        "ue5" => "ue5",
        f if f.starts_with("unity") => "unity",
        _ => "custom",
    }
}

/// kit.toml for an imported profile (no [modules]: kitctl pack writes it).
fn kit_toml(id: &str, game_tsv: &str, notes: &Notes, family: &str, lock: &CoreLock) -> Res<String> {
    let name = rows(game_tsv, "name").first().and_then(|r| r.first().copied()).unwrap_or(id).to_string();
    let v = notes.latest().ok_or("kit notes without a version")?;
    let mut t = String::from("format = \"pnk/1\"\n");
    t += &format!("id = {}\ntitle_id = \"{id}\"\nname = {}\nversion = \"{}\"\nreleased = \"{}\"\n", toml_str(&format!("peanuts/{}", id.to_lowercase())), toml_str(&name), v.version, v.date);
    let authors = notes.authors();
    if !authors.is_empty() {
        t += &format!("authors = [{}]\n", authors.iter().map(|a| toml_str(a)).collect::<Vec<_>>().join(", "));
    }
    t += &format!("license = \"GPL-3.0-only\"\nsource = \"{}/tree/main/kits/{id}\"\n", crate::feed::REPOSITORY);
    t += "\n[abi]\n";
    for (k, val) in &lock.abi {
        t += &format!("{k} = {val}\n");
    }
    let baseline = rows(game_tsv, "baseline").first().and_then(|r| r.first().and_then(|b| b.parse::<u32>().ok())).unwrap_or(0);
    if baseline > 0 {
        t += &format!("engine_baseline = {baseline}\n");
    }
    t += &format!("\n[game]\nprogram_id = \"{id}\"\nengine = \"{}\"\n", engine_of(family));
    if let Some(m) = rows(game_tsv, "romfs_marker").first().and_then(|r| r.first().copied()).filter(|m| !m.is_empty()) {
        t += &format!("romfs_marker = {}\n", toml_str(m));
    }
    let builds = rows(game_tsv, "build");
    let mut seen = std::collections::BTreeSet::new();
    for b in &builds {
        let (tag, display) = (b.first().copied().unwrap_or(""), b.get(1).copied().unwrap_or(""));
        let col = |p: &str| b.iter().find_map(|c| c.strip_prefix(p));
        let main = col("main=").ok_or_else(|| format!("build row {tag} has no main="))?;
        // A display version two builds share (or none) is told apart by the build's own tag.
        let key = if display.is_empty() || !seen.insert(display.to_string()) { format!("{display} ({tag})").trim().to_string() } else { display.to_string() };
        t += &format!("\n[builds.{}]\nmain = \"{main}\"\n", toml_str(&key));
        if let Some(sdk) = col("sdk=") {
            t += &format!("sdk = \"{sdk}\"\n");
        }
        t += "status = \"untested\"\nshaders = \"base\"\n";
    }
    t += "\n[capabilities]\nruntime_tuning = true\ntyped_patches = false\nraw_code_cuts = false\ncontent_recipes = false\nnative_screen_fill = false\ncustom_readers = false\nanchors = false\n";
    Ok(t)
}

pub fn import(repo: &Path, tree: &Path, only: &[String]) -> Res<bool> {
    let lock = CoreLock::read(repo)?;
    let today = crate::feed::now_rfc3339()[..10].to_string();
    let mut failed = Vec::new();
    for id in game_ids(tree, only)? {
        let src = tree.join("games").join(&id);
        let dest = repo.join("kits").join(&id);
        if dest.exists() {
            fs::remove_dir_all(&dest).map_err(|e| format!("{}: {e}", dest.display()))?;
        }
        for (rel, p) in walk(&src)? {
            if let Some(to) = place(&rel) {
                let out = dest.join(&to);
                fs::create_dir_all(out.parent().unwrap()).map_err(|e| e.to_string())?;
                fs::copy(&p, &out).map_err(|e| format!("{}: {e}", p.display()))?;
            }
        }
        let game_tsv = fs::read_to_string(src.join("game.tsv")).map_err(|e| format!("{id}/game.tsv: {e}"))?;
        let notes_src = tree.join("kits/games").join(format!("{id}.tsv"));
        let notes_text = if notes_src.is_file() {
            fs::read_to_string(&notes_src).map_err(|e| e.to_string())?
        } else {
            // A profile that never had a build kit: its first version is this one.
            format!("{HEAD}\nversion\t1.0.0\t{today}\t{}\n", lock.abi.get("min_app").and_then(|v| v.as_str()).unwrap_or(""))
        };
        fs::write(dest.join("NOTES.tsv"), &notes_text).map_err(|e| e.to_string())?;
        let family = match pnk_profile::convert_game_tsv(&id, game_tsv.as_bytes()) {
            Ok(c) => {
                fs::write(dest.join("profile/runtime.toml"), crate::kit::runtime_of(&id, game_tsv.as_bytes())?).map_err(|e| e.to_string())?;
                c.runtime.engine.family.clone()
            }
            Err(e) => {
                failed.push(format!("{id}: game.tsv does not convert: {e}"));
                String::new()
            }
        };
        let text = kit_toml(&id, &game_tsv, &Notes::parse(&notes_text), &family, &lock).map_err(|e| format!("{id}: {e}"))?;
        fs::write(dest.join("kit.toml"), text).map_err(|e| e.to_string())?;
        println!("{id}\timported");
    }
    for f in &failed {
        println!("{f}");
    }
    Ok(failed.is_empty())
}

/// Every profile file is in the kit folder, byte for byte, where `place` puts it, and the folder has nothing else
/// but kit.toml, NOTES.tsv and profile/runtime.toml.
pub fn verify(repo: &Path, tree: &Path, only: &[String]) -> Res<bool> {
    let (mut good, mut bad) = (0, 0);
    for id in game_ids(tree, only)? {
        let src = tree.join("games").join(&id);
        let dest = repo.join("kits").join(&id);
        let mut problems = Vec::new();
        let mut expected = std::collections::BTreeSet::new();
        for (rel, p) in walk(&src)? {
            let Some(to) = place(&rel) else { continue };
            expected.insert(to.clone());
            match fs::read(dest.join(&to)) {
                Ok(b) if b == fs::read(&p).map_err(|e| e.to_string())? => {}
                Ok(_) => problems.push(format!("{to} differs from games/{id}/{rel}")),
                Err(_) => problems.push(format!("{to} is missing (games/{id}/{rel})")),
            }
        }
        for (rel, _) in walk(&dest)? {
            if !expected.contains(&rel) && !["kit.toml", "NOTES.tsv", "profile/runtime.toml"].contains(&rel.as_str()) {
                problems.push(format!("{rel} is not in games/{id}/"));
            }
        }
        if problems.is_empty() {
            good += 1;
        } else {
            bad += 1;
            for p in problems {
                println!("{id}: {p}");
            }
        }
    }
    println!("{good} kits hold their profile byte for byte, {bad} do not");
    Ok(bad == 0)
}

#[cfg(test)]
mod tests {
    use super::place;

    #[test]
    fn each_profile_file_has_its_place() {
        assert_eq!(place("README.md").as_deref(), Some("README.md"));
        assert_eq!(place("game.tsv").as_deref(), Some("profile/game.tsv"));
        assert_eq!(place("speedfix60/a.bin").as_deref(), Some("profile/speedfix60/a.bin"));
        assert_eq!(place("shader_map.tsv").as_deref(), Some("shaders/base/shader_map.tsv"));
        assert_eq!(place("shader_edits.bin").as_deref(), Some("shaders/base/shader_edits.bin"));
        assert_eq!(place("shader_edits_optional.bin").as_deref(), Some("shaders/base/shader_edits_optional.bin"));
        assert_eq!(place("shader_first.tsv").as_deref(), Some("shaders/base/shader_first.tsv"));
        assert_eq!(place("patches.py").as_deref(), Some("extra/patches.py"));
        assert_eq!(place("vk_prewarm.bin").as_deref(), Some("seeds/vk_prewarm.bin"));
        assert_eq!(place("mod_ports/ctgpdx.tsv").as_deref(), Some("extra/mod_ports/ctgpdx.tsv"));
        assert_eq!(place("__pycache__/x.pyc"), None);
    }
}
