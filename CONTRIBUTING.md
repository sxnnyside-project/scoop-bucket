# Contributing to Sxnnyside Project Scoop Bucket

Contributions are welcome — bugs, manifest fixes, new Windows tool manifests, or documentation improvements.
This document covers how to work with the project as a contributor.

---

## Before You Start

- Search [existing issues](https://github.com/sxnnyside-project/scoop-bucket/issues) before opening a new one.
- For significant changes, open an issue first to discuss the direction before submitting PRs.
- Read the [Code of Conduct](CODE_OF_CONDUCT.md). It applies to all interactions in this project.

---

## Reporting a Bug

Open a [GitHub Issue](https://github.com/sxnnyside-project/scoop-bucket/issues/new/choose) using the bug report template.

Include:
- What you expected to happen
- What actually happened (include Scoop output logs)
- Steps to reproduce
- Environment details (Windows version, Scoop version, PowerShell version)

---

## Proposing a Feature or Manifest

Open a [GitHub Issue](https://github.com/sxnnyside-project/scoop-bucket/issues/new/choose) using the feature request template.

---

## Workflow

1. Fork the repository and create a branch from `main`.
2. Name your branch descriptively — `fix/obfusku-manifest-url`, `feat/new-app-manifest`.
3. Make your changes in `bucket/<app>.json`.
4. Validate your manifest syntax using `python3 scripts/test-manifests.py`.
5. Open a pull request against `main` with a clear description of what changed and why.

---

## Pull Request Checklist

Before submitting:

- [ ] All manifests are valid JSON and pass `python3 scripts/test-manifests.py`
- [ ] SHA256 checksums match the upstream release assets exactly
- [ ] Changes are described in [CHANGELOG.md](CHANGELOG.md) under `[Unreleased]`
- [ ] The PR description explains what changed and why

---

## Commit Style

This project uses [Conventional Commits](https://www.conventionalcommits.org/en/v1.0.0/). Every commit message must follow the format:

```
<type>(<scope>): <short description>
```

Examples:
- `feat(manifest): add new-tool v1.0.0`
- `fix(obfusku): update 64-bit download hash`
- `docs: update installation instructions in README`
