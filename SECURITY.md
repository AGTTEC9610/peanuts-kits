# Security

A kit decides how the app builds and runs a game on many phones, so its trust chain matters ([keys](peanuts-docs/maintainers/keys.md)).

## Reporting

Report privately, never in an issue: the repository's **Security › Report a vulnerability** (a GitHub private advisory). Examples: a kit that
can make the app run code or write outside its folder, a way around the signature check or the tiers, a release key or certificate that
seems exposed, a workflow that a pull request can make run its own code with the repository's token.

You get an answer within a week. A fix comes as a release (a kit) or an app release (the reader, pnk-crates); a key is revoked at once.

## What is out of scope

The games themselves, and problems of the app that have nothing to do with kits: those go to [Peanuts Native](https://github.com/igawa6/peanuts-native/security).
