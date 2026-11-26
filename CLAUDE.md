# Sxnnyside Project Scoop Bucket

## Purpose
Official Scoop bucket for Sxnnyside Project and Core Red CLI tools on Windows.

## Topology
monolithic — bucket/ contains JSON manifests distributing prebuilt Windows binaries and release archives.

## Commands
- `python3 scripts/test-manifests.py` — validate all manifests in bucket/ (JSON syntax, schema, fields)
- `python3 scripts/test-manifests.py --verify-network` — check remote URLs respond and hashes match
- `scoop checkver <app>` — check for newer upstream releases
- `scoop install bucket/<app>.json` — test installing a manifest locally on Windows

## Where things go
| What | Where |
|---|---|
| Scoop manifests | `bucket/<name>.json` |
| Verification scripts | `scripts/` |
| Workflows | `.github/workflows/` |
| Documentation | `README.md`, `docs/` |

## Conventions
- Source of truth: manifests point to official releases of upstream repositories (`github.com/sxnnyside-project` and `github.com/core-red-project`).
- Every manifest requires `version`, `description`, `homepage`, `license`, `architecture.64bit.url`, `architecture.64bit.hash`, `bin`, `checkver`, and `autoupdate`.
- Manifest filenames are clean kebab-case matching application name without redundant `-cli` suffixes (`animoria.json`, `debuggatha.json`, `obfusku.json`, `obfusku-lsp.json`, `psychoquine.json`, `somnia.json`, `tensorsuggestlite.json`).
- Manifest JSON files use 4-space indentation and sorted fields standard in Scoop buckets.
- Never edit `url`/`hash` manually for routine release bumps; use the Excavator / autoupdate workflow.

## Do not
- Do not add unsupported 32-bit (`32bit`) architectures unless upstream explicitly ships 32-bit Windows binaries.
- Do not introduce untrusted third-party download mirrors.
