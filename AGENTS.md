# Agents

Instructions for coding agents working in this repository. People: [CONTRIBUTING.md](CONTRIBUTING.md).

- Read [peanuts-docs/agents/README.md](peanuts-docs/agents/README.md) before a game, and [Make a kit](peanuts-docs/creators/README.md) before a kit.
- A kit is `kits/<title ID>/` and nothing else ([the kit folder](peanuts-docs/creators/kit-folder.md)). Never edit `[modules]` in kit.toml,
  a generated file, or a kit's tables by hand-reformatting: their bytes are hashed.
- Run `kitctl check` on what you changed and `python3 -m unittest discover -s tests` before saying a change is done; a device run is a
  device run, say which ran.
- Never add game files, keys, firmware, or anything extracted from a game; never code to a kit (code is `extra/`).
- Commits carry the person who made the change only: no AI tool as author or co-author, no generated-with lines.
