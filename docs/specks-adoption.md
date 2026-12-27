# Specks adoption log

- `npx @lbsa71/specks@0.11.0 --version` returned `0.11.0`. Adoption commands use this pinned release.
- The initial assessment found a README-only `HEAD` at `b4f6fd8`. The existing simulator passed its tests and was checkpointed locally as `5bd19fa` before baselining.
- The CLI smoke test uses a subprocess and the filesystem. It runs separately from the in-memory simulation tests.
- `specks-baseline.json` was created once on clean `main` and committed as `a6d858f`. Specks uses the authenticated Codex CLI for ratings. The unit suite uses Python's standard library and runs without a setup command.
- The first rating was inconclusive because the standalone CLI could not start sessions with the original models. Standalone connectivity probes succeeded with `gpt-5.6-terra` and `gpt-5.6-sol`. Those models are now configured for first-pass test and metadata reviews and for general reviews and retries, respectively.
- The pilot for [SPEC-001#REQ-001](../specs/001-live-births/specks.md#req-001-sum-the-live-birth-pathways) passed the independent test, contract, and behavior reviews. The passing audit is in `bdb0a70`. The approval covers the four-line `AgeFertility.births` span. The remaining legacy spans are outside the pilot.
- `run --once` started the separate README coverage review. Its worker could connect to Codex but could not provision the desktop command runtime to read project files. Specks recorded the open question in `specs/README.md` in `cba647b`. A read-only probe reproduced that provisioning error.
- A retry with Codex 0.180.0 read the same test file successfully from a Windows user shell launched independently by Explorer. The nested desktop launch failed at command provisioning. The independent Specks worker then hit `Access is denied` reading the packaged specification guide in npm's default cache. Running the pinned package from a temporary npm cache made the byte-identical guide available to the read-only worker. [Codex Windows launch issue](https://github.com/openai/codex/issues/69167).
- Specks completed the README coverage review in `e701aef` and recorded 28 blocked drafts, `SPEC-002` through `SPEC-029`. `specks check` reports the missing reciprocal decision references while the draft acceptance criteria and decisions await review.

For future README reviews on this Windows machine, run from a PowerShell opened independently of the desktop agent.

```powershell
npx --cache (Join-Path $env:TEMP 'specks-npm-cache') --yes @lbsa71/specks@0.11.0 run --once
```
