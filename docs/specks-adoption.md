# Specks adoption log

- `npx @lbsa71/specks@0.11.0 --version` returned `0.11.0`. Adoption commands use this pinned release.
- The initial assessment found a README-only `HEAD` at `b4f6fd8`. The existing simulator passed its tests and was checkpointed locally as `5bd19fa` before baselining.
- The CLI smoke test uses a subprocess and the filesystem. It runs separately from the in-memory simulation tests.
- `specks-baseline.json` was created once on clean `main` and committed as `a6d858f`. Specks uses the authenticated Codex CLI for ratings. The unit suite uses Python's standard library and runs without a setup command.
