#!/usr/bin/env python3
"""Validation script for Sxnnyside Project Scoop Bucket manifests.

Validates:
1. JSON syntax and formatting
2. Required Scoop manifest fields
3. Valid 64-bit architecture declaration with URL and SHA256 hash
4. Optional network verification (--verify-network) for remote URL availability and checksum matching
"""

import argparse
import hashlib
import json
import re
import sys
import urllib.request
from pathlib import Path

REQUIRED_ROOT_FIELDS = ["version", "description", "homepage", "license", "architecture", "bin"]
SHA256_HEX_PATTERN = re.compile(r"^[0-9a-f]{64}$", re.IGNORECASE)


def validate_manifest(file_path: Path, verify_network: bool = False) -> list[str]:
    errors = []
    try:
        content = file_path.read_text(encoding="utf-8")
        manifest = json.loads(content)
    except Exception as e:
        return [f"Failed to parse JSON: {e}"]

    # 1. Check required root fields
    for field in REQUIRED_ROOT_FIELDS:
        if field not in manifest:
            errors.append(f"Missing required field: '{field}'")

    # 2. Check architecture
    arch = manifest.get("architecture", {})
    if not isinstance(arch, dict) or "64bit" not in arch:
        errors.append("Manifest must declare 'architecture.64bit'")
    else:
        arch_64 = arch["64bit"]
        if not isinstance(arch_64, dict):
            errors.append("'architecture.64bit' must be an object")
        else:
            url = arch_64.get("url")
            hash_val = arch_64.get("hash")

            if not url or not isinstance(url, str) or not url.startswith("http"):
                errors.append(f"Invalid or missing url in architecture.64bit: {url}")

            if not hash_val or not isinstance(hash_val, str) or not SHA256_HEX_PATTERN.match(hash_val):
                errors.append(f"Invalid or missing SHA256 hash in architecture.64bit: {hash_val}")

            # Optional network verification
            if verify_network and url and hash_val and SHA256_HEX_PATTERN.match(hash_val):
                print(f"  [Network] Downloading {file_path.name} asset: {url}")
                try:
                    req = urllib.request.Request(url, headers={"User-Agent": "Sxnnyside-Scoop-CI/1.0"})
                    with urllib.request.urlopen(req, timeout=60) as resp:
                        if resp.status not in (200, 302):
                            errors.append(f"Remote URL returned HTTP status {resp.status}: {url}")
                        else:
                            hasher = hashlib.sha256()
                            while chunk := resp.read(65536):
                                hasher.update(chunk)
                            actual_hash = hasher.hexdigest().lower()
                            if actual_hash != hash_val.lower():
                                errors.append(f"Hash mismatch! Manifest has {hash_val}, downloaded file has {actual_hash}")
                            else:
                                print(f"  [Network] SHA256 verified successfully: {actual_hash}")
                except Exception as net_err:
                    errors.append(f"Network error downloading {url}: {net_err}")

    # 3. Check bin definition
    bin_def = manifest.get("bin")
    if not bin_def:
        errors.append("Manifest 'bin' cannot be empty")

    return errors


def main() -> int:
    parser = argparse.ArgumentParser(description="Validate Scoop manifests in bucket/")
    parser.add_argument("--verify-network", action="store_true", help="Download assets and verify sha256 checksums")
    parser.add_argument("--bucket-dir", type=Path, default=Path("bucket"), help="Path to bucket directory")
    args = parser.parse_args()

    bucket_dir = args.bucket_dir
    if not bucket_dir.is_dir():
        print(f"Error: {bucket_dir} is not a directory", file=sys.stderr)
        return 1

    manifest_files = sorted(bucket_dir.glob("*.json"))
    if not manifest_files:
        print(f"Error: No .json manifest files found in {bucket_dir}", file=sys.stderr)
        return 1

    print(f"Validating {len(manifest_files)} manifests in {bucket_dir}/...")
    total_errors = 0

    for manifest_path in manifest_files:
        print(f"Checking {manifest_path.name}...")
        errs = validate_manifest(manifest_path, verify_network=args.verify_network)
        if errs:
            total_errors += len(errs)
            for err in errs:
                print(f"  ERROR: {err}", file=sys.stderr)
        else:
            print(f"  PASS: {manifest_path.name} is valid.")

    if total_errors > 0:
        print(f"\nFAILED: {total_errors} error(s) found across manifests.", file=sys.stderr)
        return 1

    print(f"\nSUCCESS: All {len(manifest_files)} manifests passed validation.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
