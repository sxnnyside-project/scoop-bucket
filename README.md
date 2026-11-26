# Sxnnyside Project Scoop Bucket

![License](https://img.shields.io/badge/License-MIT-green)
[![CI](https://github.com/sxnnyside-project/scoop-bucket/actions/workflows/ci.yml/badge.svg)](https://github.com/sxnnyside-project/scoop-bucket/actions/workflows/ci.yml)

<p align="center">
  <strong>Multi-language ✦ Windows CLIs ✦ Sxnnyside Project</strong><br>
  <em>Official Scoop bucket for Sxnnyside Project and Core Red CLI tools on Windows.</em>
</p>

<p align="center">
  <a href="#about">About</a> ✦
  <a href="#features">Features</a> ✦
  <a href="#installation">Installation</a> ✦
  <a href="#usage">Usage</a> ✦
  <a href="#manifests">Manifests</a> ✦
  <a href="#architecture">Architecture</a> ✦
  <a href="#verify">Verify</a> ✦
  <a href="#compatibility">Compatibility</a> ✦
  <a href="#contributing">Contributing</a>
</p>

---

## About

**Sxnnyside Project Scoop Bucket** is the official [Scoop](https://scoop.sh) bucket that distributes prebuilt Windows CLI and developer tools published across the Sxnnyside Project and Core Red ecosystem.

Each tool lives in its own repository with its own release cycle; this bucket is the single, unified entry point to install and update any of them via `scoop` on Windows, matching the Homebrew tap available on macOS and Linux.

### Philosophy

> *"One bucket, every Sxnnyside Project Windows CLI — verified checksums, reproducible installs, and zero clutter."*

## Features

- **animoria**: Find unused and duplicate visual assets (Lottie, Rive, SVG) in app and game projects.
- **debuggatha**: Repo-aware code reviewer for AI coding agents with rule-traced findings.
- **obfusku**: Symbolic Primacy, Strict Hindley-Milner, Tail-Call-Optimized Language runtime and CLI.
- **obfusku-lsp**: Standalone Language Server Protocol (LSP) server for Obfusku editor integrations.
- **psychoquine**: Meta-programming engine that generates quines across 18 languages.
- **somnia**: Zero-allocation C++20 procedural audio engine streaming ambient melodies to microcontrollers and terminals.
- **tensorsuggestlite**: Configuration-driven text classification models with TensorFlow/Keras and TFLite export.

## Installation

### Prerequisites

- Windows 10 / 11 (64-bit)
- [Scoop](https://scoop.sh) installed in PowerShell:
  ```powershell
  Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope CurrentUser
  Invoke-RestMethod -Uri https://get.scoop.sh | Invoke-Expression
  ```

### Add the bucket

```powershell
scoop bucket add sxnnyside https://github.com/sxnnyside-project/scoop-bucket
```

### Install tools

Install any tool with `scoop install <manifest>`:

```powershell
# Install Obfusku programming language CLI
scoop install obfusku

# Install Obfusku Language Server
scoop install obfusku-lsp

# Install Debuggatha code reviewer
scoop install debuggatha

# Install Animoria asset discovery suite
scoop install animoria

# Install PsychoQuine
scoop install psychoquine

# Install Somnia procedural audio engine
scoop install somnia

# Install TensorSuggestLite
scoop install tensorsuggestlite
```

Or install directly without adding the bucket first:

```powershell
scoop install https://raw.githubusercontent.com/sxnnyside-project/scoop-bucket/main/bucket/obfusku.json
```

## Usage

```powershell
# Verify Obfusku installation
obfusku --version
obfusku repl

# Verify Debuggatha installation
debuggatha --help

# Verify Animoria installation
animoria --version

# Update all tools to the latest release
scoop update *
```

## Manifests

| Tool | Version | Description | Homepage | Upstream Repository |
|---|---|---|---|---|
| `animoria` | `2.4.0` | Find unused and duplicate visual assets | [animoria](https://extensions.sxnnysideproject.com/en/animoria/) | [sxnnyside-project/animoria](https://github.com/sxnnyside-project/animoria) |
| `debuggatha` | `0.3.0` | Repo-aware code reviewer for AI coding agents | [debuggatha](https://extensions.sxnnysideproject.com/en/debuggatha/) | [sxnnyside-project/debuggatha](https://github.com/sxnnyside-project/debuggatha) |
| `obfusku` | `1.1.0` | Symbolic Primacy, Strict Hindley-Milner Language | [obfusku](https://extensions.sxnnysideproject.com/en/obfusku/) | [core-red-project/obfusku](https://github.com/core-red-project/obfusku) |
| `obfusku-lsp` | `1.1.0` | Language Server Protocol server for Obfusku | [obfusku-lsp](https://extensions.sxnnysideproject.com/en/obfusku/) | [core-red-project/obfusku](https://github.com/core-red-project/obfusku) |
| `psychoquine` | `0.2.0` | Meta-programming quine generator | [psychoquine](https://extensions.sxnnysideproject.com/en/psychoquine/) | [core-red-project/psychoquine-cli](https://github.com/core-red-project/psychoquine-cli) |
| `somnia` | `0.6.0` | Zero-allocation C++20 procedural audio engine | [somnia](https://www.sxnnysideproject.com/en/realms/core-red-project/#somnia) | [core-red-project/somnia](https://github.com/core-red-project/somnia) |
| `tensorsuggestlite` | `2.1.0` | Configuration-driven text classification with TFLite export | [tensorsuggestlite](https://extensions.sxnnysideproject.com/en/tensorsuggestlite/) | [core-red-project/tensorsuggestlite](https://github.com/core-red-project/tensorsuggestlite) |

## Architecture

```
scoop-bucket/
├── bucket/            # One JSON manifest per Windows application
│   ├── animoria.json
│   ├── debuggatha.json
│   ├── obfusku.json
│   ├── obfusku-lsp.json
│   ├── psychoquine.json
│   ├── somnia.json
│   └── tensorsuggestlite.json
├── scripts/           # Validation and test scripts
│   └── test-manifests.py
├── .github/
│   ├── workflows/     # CI validation and automated excavator workflows
│   │   ├── ci.yml
│   │   └── excavator.yml
│   ├── ISSUE_TEMPLATE/
│   ├── CODEOWNERS
│   └── FUNDING.yml
└── docs/              # Documentation assets
```

## Verify

Every manifest specifies a SHA256 cryptographic checksum matching the release asset from upstream. Scoop validates the checksum automatically on download before running the application.

To verify a downloaded file manually in PowerShell:

```powershell
Get-FileHash -Algorithm SHA256 <downloaded-file>
```

## Compatibility

| Platform | Architecture | Supported OS |
|---|---|---|
| Windows | `x86_64` (64-bit) | Windows 10 (1809+) / Windows 11 / Windows Server 2019+ |

## Contributing

Contributions are accepted. See [CONTRIBUTING.md](CONTRIBUTING.md) for guidelines.

Before contributing, read the [Code of Conduct](CODE_OF_CONDUCT.md).

## License

This project is licensed under the MIT License — see the [LICENSE](LICENSE) file for details.

---

<p align="center">
  <strong>Sxnnyside Project Scoop Bucket</strong> — A Sxnnyside Project<br>
  <em>&copy; 2026 Sxnnyside Project</em>
</p>
