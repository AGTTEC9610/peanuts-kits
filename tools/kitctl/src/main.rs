// SPDX-License-Identifier: GPL-3.0-only
// Copyright (C) 2026 davdxpx

//! kitctl: the one tool of peanuts-kits. It imports Peanuts Native game profiles as kit folders, checks kits, packs
//! them into `.pnk` archives (unsigned for a pull request, signed for a release), and writes a release's feed, index
//! and notes. Every format rule comes from pnk-crates, the same code the app reads kits with.

mod feed;
mod import;
mod kit;
mod notes;
mod reports;

use std::collections::HashMap;
use std::path::{Path, PathBuf};
use std::process::ExitCode;

pub type Res<T> = Result<T, String>;

const USAGE: &str = "Usage (run from anywhere inside the repository):
  kitctl check [<title ID>...] [--index <index.json>]   check kits (all without IDs); --index: a release's index, so a changed
                                                       kit without a new version is refused
  kitctl pack [<title ID>...] --out <dir> [--key <key file> --cert <kit.cert>]
                                                       write <title ID>-<version>.pnk files, signed when --key is given
                                                       (passphrase: PNK_KEYS_PASSPHRASE_FILE, else asked)
  kitctl verify --dist <dir> --root-keys <root_keys.toml>
                                                       every .pnk in <dir> opens as Official with these root keys, today
  kitctl feed --dist <dir> --tag <release tag> --out <dir> [--previous <index.json>] [--channel stable]
                                                       write feed.json, index.json and upload.txt for a release
  kitctl sign-feed <feed.json> --key <key file>        write <feed.json>.sig (Ed25519, hex)
  kitctl notes --index <index.json> [--previous <index.json>]
                                                       print the release notes (Markdown) of what changed
  kitctl runtime [<title ID>...]                       write profile/runtime.toml from profile/game.tsv (after a game.tsv change)
  kitctl tested [<title ID>...]                        print how far each game version was tried, from tests.toml
  kitctl list                                          print every kit: title ID, version, name
  kitctl import <peanuts-native tree> [--only <title ID>...]
                                                       turn games/<title ID>/ profiles into kit folders
  kitctl verify-import <peanuts-native tree> [--only <title ID>...]
                                                       prove each kit folder holds its profile's files byte for byte";

fn main() -> ExitCode {
    let args: Vec<String> = std::env::args().skip(1).collect();
    match run(&args) {
        Ok(true) => ExitCode::SUCCESS,
        Ok(false) => ExitCode::from(1),
        Err(e) => {
            eprintln!("kitctl: {e}");
            ExitCode::from(2)
        }
    }
}

/// Positional arguments and `--name value` options (an option may repeat).
pub struct Args {
    pub pos: Vec<String>,
    pub opts: HashMap<String, Vec<String>>,
}

impl Args {
    fn parse(raw: &[String]) -> Res<Self> {
        let (mut pos, mut opts) = (Vec::new(), HashMap::<String, Vec<String>>::new());
        let mut it = raw.iter();
        while let Some(a) = it.next() {
            if let Some(name) = a.strip_prefix("--") {
                let v = it.next().ok_or_else(|| format!("--{name} needs a value"))?;
                opts.entry(name.to_string()).or_default().push(v.clone());
            } else {
                pos.push(a.clone());
            }
        }
        Ok(Self { pos, opts })
    }
    pub fn one(&self, name: &str) -> Option<&str> {
        self.opts.get(name).and_then(|v| v.last()).map(String::as_str)
    }
    pub fn need(&self, name: &str) -> Res<&str> {
        self.one(name).ok_or_else(|| format!("--{name} is needed\n\n{USAGE}"))
    }
    pub fn all(&self, name: &str) -> Vec<String> {
        self.opts.get(name).cloned().unwrap_or_default()
    }
}

fn run(raw: &[String]) -> Res<bool> {
    let Some((cmd, rest)) = raw.split_first() else {
        println!("{USAGE}");
        return Ok(false);
    };
    let args = Args::parse(rest)?;
    match cmd.as_str() {
        "check" => {
            let repo = repo_root()?;
            let index = args.one("index").map(|p| feed::read_index(Path::new(p))).transpose()?;
            kit::check_all(&repo, &ids_or_all(&repo, &args.pos)?, index.as_ref())
        }
        "pack" => {
            let repo = repo_root()?;
            let signer = match args.one("key") {
                Some(k) => Some(kit::Signer::load(Path::new(k), Path::new(args.need("cert")?))?),
                None => None,
            };
            kit::pack_all(&repo, &ids_or_all(&repo, &args.pos)?, Path::new(args.need("out")?), signer.as_ref())
        }
        "runtime" => {
            let repo = repo_root()?;
            kit::write_runtime(&repo, &ids_or_all(&repo, &args.pos)?)
        }
        "verify" => kit::verify_signed(Path::new(args.need("dist")?), Path::new(args.need("root-keys")?)),
        "feed" => feed::write_release(
            &repo_root()?,
            Path::new(args.need("dist")?),
            args.need("tag")?,
            Path::new(args.need("out")?),
            args.one("previous").map(Path::new),
            args.one("channel").unwrap_or("stable"),
        ),
        "sign-feed" => {
            let file = args.pos.first().ok_or("sign-feed needs the feed file")?;
            feed::sign_feed(Path::new(file), Path::new(args.need("key")?))
        }
        "notes" => {
            let now = feed::read_index(Path::new(args.need("index")?))?;
            let before = args.one("previous").map(|p| feed::read_index(Path::new(p))).transpose()?;
            print!("{}", notes::release_notes(&repo_root()?, &now, before.as_ref())?);
            Ok(true)
        }
        "tested" => {
            let repo = repo_root()?;
            reports::print_all(&repo, &ids_or_all(&repo, &args.pos)?)
        }
        "list" => {
            let repo = repo_root()?;
            for id in kit::all_ids(&repo)? {
                let t = kit::KitToml::read(&repo.join("kits").join(&id))?;
                println!("{id}\t{}\t{}", t.version, t.name);
            }
            Ok(true)
        }
        "import" => {
            let tree = args.pos.first().ok_or("import needs the peanuts-native tree")?;
            import::import(&repo_root()?, Path::new(tree), &args.all("only"))
        }
        "verify-import" => {
            let tree = args.pos.first().ok_or("verify-import needs the peanuts-native tree")?;
            import::verify(&repo_root()?, Path::new(tree), &args.all("only"))
        }
        "help" | "-h" | "--help" => {
            println!("{USAGE}");
            Ok(true)
        }
        other => Err(format!("unknown command {other:?}\n\n{USAGE}")),
    }
}

/// The repository root: the nearest folder up from here that holds core.lock and kits/.
pub fn repo_root() -> Res<PathBuf> {
    let mut d = std::env::current_dir().map_err(|e| e.to_string())?;
    loop {
        if d.join("core.lock").is_file() && d.join("kits").is_dir() {
            return Ok(d);
        }
        if !d.pop() {
            return Err("not inside peanuts-kits (no core.lock and kits/ above this folder)".into());
        }
    }
}

fn ids_or_all(repo: &Path, pos: &[String]) -> Res<Vec<String>> {
    if pos.is_empty() {
        return kit::all_ids(repo);
    }
    for id in pos {
        if !kit::is_title_id(id) && id != kit::FIXES_ID {
            return Err(format!("{id:?} is not a kit folder name (16 upper-case hex digits, or {})", kit::FIXES_ID));
        }
    }
    Ok(pos.to_vec())
}
