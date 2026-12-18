# trust

The public half of the kits' trust chain, as pnk-keys writes it ([keys](../peanuts-docs/maintainers/keys.md)):

- `public/root_keys.toml`: the root key the app carries (`peanuts-root`).
- `public/delegations.toml`, `public/revocations.toml`: root-signed; they come with the first key ceremony.
- `certs/kits-ci.cert`: the root's certificate for the release key, which every released kit carries as `kit.cert`.

Private keys are never here.
