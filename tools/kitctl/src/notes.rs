// SPDX-License-Identifier: GPL-3.0-only
// Copyright (C) 2026 igawa6, davdxpx and contributors

//! NOTES.tsv: a kit's versions, newest first, and what each changed, in the words players read in the app and in the
//! release notes. The format is Peanuts Native's kit notes (`kits/games/<title ID>.tsv`, KitNotes), kept as it is:
//!
//! ```text
//! # kit notes	format 1
//! known	<an issue players should know, for as long as it is true>
//! version	<X.Y.Z>	<YYYY-MM-DD>	<app line>	[<SHA-256 of that version's kit, in the old format>]
//! <kind>	<what players get>	[<GitHub logins, comma-separated>]	[<pull request numbers, comma-separated>]
//! ```

use std::collections::BTreeSet;
use std::fs;
use std::path::Path;

use crate::Res;
use crate::feed::Index;

pub const HEAD: &str = "# kit notes\tformat 1";
/// A row's kind: where it comes from, new, a game version, fixed, another default, shaders, no longer (or not) in it.
pub const KINDS: [&str; 7] = ["about", "new", "game", "fixed", "changed", "shaders", "not"];

pub struct Version {
    pub version: String,
    pub date: String,
    pub rows: Vec<Row>,
}

pub struct Row {
    pub kind: String,
    pub text: String,
    pub authors: Vec<String>,
    pub prs: Vec<String>,
}

pub struct Notes {
    pub known: Vec<String>,
    pub versions: Vec<Version>,
    problems: Vec<String>,
}

impl Notes {
    pub fn read(path: &Path) -> Res<Self> {
        let text = fs::read_to_string(path).map_err(|e| format!("NOTES.tsv: {e}"))?;
        Ok(Self::parse(&text))
    }

    pub fn parse(text: &str) -> Self {
        let mut n = Notes { known: Vec::new(), versions: Vec::new(), problems: Vec::new() };
        if text.lines().next() != Some(HEAD) {
            n.problems.push(format!("NOTES.tsv: its first line must be {HEAD:?}"));
        }
        if text.contains('\r') {
            n.problems.push("NOTES.tsv: LF line ends only".into());
        }
        for (i, line) in text.lines().enumerate() {
            if line.is_empty() || line.starts_with('#') {
                continue;
            }
            let c: Vec<&str> = line.split('\t').collect();
            let at = |m: &str| format!("NOTES.tsv line {}: {m}", i + 1);
            match c[0] {
                "known" if (2..=4).contains(&c.len()) => n.known.push(c[1].to_string()),
                "version" if c.len() >= 4 => {
                    if !semver(c[1]) {
                        n.problems.push(at(&format!("{:?} is not a version X.Y.Z", c[1])));
                    }
                    if !date(c[2]) {
                        n.problems.push(at(&format!("{:?} is not a date YYYY-MM-DD", c[2])));
                    }
                    n.versions.push(Version { version: c[1].into(), date: c[2].into(), rows: Vec::new() });
                }
                k if KINDS.contains(&k) && (2..=4).contains(&c.len()) => {
                    let authors: Vec<String> =
                        c.get(2).filter(|s| !s.is_empty()).map(|s| s.split(',').map(String::from).collect()).unwrap_or_default();
                    let prs: Vec<String> =
                        c.get(3).filter(|s| !s.is_empty()).map(|s| s.split(',').map(String::from).collect()).unwrap_or_default();
                    if prs.iter().any(|p| p.is_empty() || !p.bytes().all(|b| b.is_ascii_digit())) {
                        n.problems.push(at("the fourth column is pull request numbers, comma-separated"));
                    }
                    let row = Row { kind: k.into(), text: c[1].into(), authors, prs };
                    match n.versions.last_mut() {
                        Some(v) => v.rows.push(row),
                        None => n.problems.push(at("a row before the first version row")),
                    }
                }
                _ => n.problems.push(at(&format!(
                    "unknown row; rows are known, version, or one of {} (columns: kind, text, authors, pull request)",
                    KINDS.join(", ")
                ))),
            }
        }
        for w in n.versions.windows(2) {
            if !newer(&w[0].version, &w[1].version) {
                n.problems.push(format!("NOTES.tsv: version {} is not newer than {} below it", w[0].version, w[1].version));
            }
        }
        n
    }

    pub fn problems(&self) -> Vec<String> {
        self.problems.clone()
    }

    pub fn latest(&self) -> Option<&Version> {
        self.versions.first()
    }

    /// Everyone named in any row, in the order they first appear.
    pub fn authors(&self) -> Vec<String> {
        let mut seen = BTreeSet::new();
        let mut out = Vec::new();
        for v in &self.versions {
            for r in &v.rows {
                for a in &r.authors {
                    if seen.insert(a.clone()) {
                        out.push(a.clone());
                    }
                }
            }
        }
        out
    }

    /// The versions newer than `since` (all when None), newest first.
    pub fn since(&self, since: Option<&str>) -> Vec<&Version> {
        self.versions.iter().take_while(|v| since != Some(v.version.as_str())).collect()
    }
}

fn nums(v: &str) -> Option<Vec<u64>> {
    v.split('.').map(|p| p.parse().ok()).collect()
}

pub fn semver(v: &str) -> bool {
    nums(v).is_some_and(|n| n.len() == 3) && !v.split('.').any(|p| p.len() > 1 && p.starts_with('0'))
}

pub fn newer(a: &str, b: &str) -> bool {
    matches!((nums(a), nums(b)), (Some(x), Some(y)) if x > y)
}

fn date(d: &str) -> bool {
    let b = d.as_bytes();
    b.len() == 10 && b[4] == b'-' && b[7] == b'-' && d.bytes().enumerate().all(|(i, c)| i == 4 || i == 7 || c.is_ascii_digit())
}

/// The release notes of `now` against `before`: new kits, then updated ones, each with its rows, linked to their PRs.
pub fn release_notes(repo: &Path, now: &Index, before: Option<&Index>) -> Res<String> {
    let (mut added, mut updated) = (Vec::new(), Vec::new());
    for (id, e) in &now.kits {
        match before.and_then(|b| b.kits.get(id)) {
            None => added.push((id, e, None)),
            Some(old) if old.version != e.version => updated.push((id, e, Some(old.version.clone()))),
            _ => {}
        }
    }
    let mut md = String::new();
    let count = |n: usize, one: &str, many: &str| if n == 1 { format!("1 {one}") } else { format!("{n} {many}") };
    md.push_str(&format!(
        "{}, {}. {} kits in all.\n",
        count(added.len(), "new game", "new games"),
        count(updated.len(), "updated game", "updated games"),
        now.kits.len()
    ));
    for (title, list) in [("New games", &added), ("Updated games", &updated)] {
        if list.is_empty() {
            continue;
        }
        md.push_str(&format!("\n## {title}\n"));
        for (id, e, old) in list.iter() {
            let notes = Notes::read(&repo.join("kits").join(id).join("NOTES.tsv"))?;
            let from = old.as_deref().map(|o| format!(" ({o} → {})", e.version)).unwrap_or_else(|| format!(" ({})", e.version));
            md.push_str(&format!("\n### {}{from}\n", e.name));
            for v in notes.since(old.as_deref()) {
                for r in &v.rows {
                    let by = if r.authors.is_empty() {
                        String::new()
                    } else {
                        format!(" by {}", r.authors.iter().map(|a| format!("@{a}")).collect::<Vec<_>>().join(", "))
                    };
                    let pr = if r.prs.is_empty() { String::new() } else { format!(" ({})", r.prs.iter().map(|n| format!("#{n}")).collect::<Vec<_>>().join(", ")) };
                    md.push_str(&format!("- {}{}{by}{pr}\n", label(&r.kind), r.text));
                }
            }
            for k in &notes.known {
                md.push_str(&format!("- Known: {k}\n"));
            }
        }
    }
    Ok(md)
}

/// The words a row's kind gets in the release notes.
fn label(kind: &str) -> &'static str {
    match kind {
        "new" => "New: ",
        "fixed" => "Fixed: ",
        "changed" => "Changed: ",
        "shaders" => "Shaders: ",
        "game" => "Game version: ",
        "not" => "No longer: ",
        _ => "",
    }
}

#[cfg(test)]
mod tests {
    use super::*;

    #[test]
    fn reads_the_app_notes_format() {
        let n = Notes::parse(&format!(
            "{HEAD}\nknown\tOnline is off.\nversion\t1.1.0\t2026-12-09\t0.2.0\tabc\nnew\tLocal play.\tdavdxpx,igawa6\t1225,1226\nversion\t1.0.0\t2026-11-16\t0.1.2\n"
        ));
        assert!(n.problems().is_empty(), "{:?}", n.problems());
        assert_eq!(n.latest().unwrap().version, "1.1.0");
        assert_eq!(n.authors(), ["davdxpx", "igawa6"]);
        assert_eq!(n.since(Some("1.0.0")).len(), 1);
    }

    #[test]
    fn refuses_older_above_newer_and_bad_rows() {
        let n = Notes::parse(&format!("{HEAD}\nversion\t1.0.0\t2026-11-16\t0.1.2\nversion\t1.0.1\t2026-11-17\t0.1.2\nwhat\tx\n"));
        assert_eq!(n.problems().len(), 2, "{:?}", n.problems());
        assert!(!semver("1.02.0") && semver("10.2.0") && newer("1.10.0", "1.9.9"));
    }
}
