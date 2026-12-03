# AGENTS.md — `@hackmd/api` (Node.js client)

## Releasing a new version

Branches: `develop` is the integration branch, and `master` holds released code. Publishing is done by `.github/workflows/publish.yml`:

- Pushing a `nodejs-v*` tag builds the package, runs `pnpm publish` to npm `latest` (OIDC trusted publishing) and publishes a GitHub release marked latest, with notes generated from the PRs merged since the previous stable tag.
- Every push to `develop` that touches `nodejs/`, `spec/` or `pnpm-lock.yaml` publishes `<version>-beta.<timestamp>.<sha>` to the npm `beta` tag. Nothing needs to be done by hand for this.
- Tags are prefixed per language because this repository holds several clients (`nodejs-v*`, `python-v*`, `rust-v*`, `go/v*`). Releases before 2.9.0 used plain `v*` tags.
- The repository root is a pnpm workspace (`nodejs` and `examples/*`) with one `pnpm-lock.yaml`; the OpenAPI spec lives at `spec/hackmd-openapi.json`.

Steps (shown for a minor release, `X.Y.0`):

1. Start from up-to-date `develop` and verify it:
   ```bash
   git fetch origin
   git checkout -b release/X.Y.0 origin/develop
   cd nodejs && pnpm install --frozen-lockfile && pnpm build && pnpm test
   ```
2. Bump `version` in `nodejs/package.json`, without creating a git tag. Commit it as `chore: bump to X.Y.0` and push the branch.
3. Open a PR titled `Release X.Y.0` from `release/X.Y.0` into **`master`**. In the body, list the commits it brings in. Merge it with a **merge commit**, not squash.
4. Tag the master merge commit. Pushing the tag triggers the npm publish:
   ```bash
   git checkout master && git pull
   git tag nodejs-vX.Y.0 && git push origin nodejs-vX.Y.0
   ```
5. Merge `master` back into `develop` and push, so the bump is on `develop`.
6. Confirm the "Publish to NPM" run for the tag passed, and that `npm view @hackmd/api dist-tags.latest` shows `X.Y.0`. The registry can take a minute or two to update.
7. Check the GitHub release for `vX.Y.0`. Its notes are generated automatically; edit them if the release needs highlights or upgrade notes.

For a patch or major release, use the same steps with the matching version number.
