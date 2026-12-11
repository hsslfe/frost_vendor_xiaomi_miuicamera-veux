#!/usr/bin/env python3
"""Reconstruct the clean unsigned Leica CV APK from the stock prebuilt."""
import hashlib
import os
from pathlib import Path
import subprocess
import sys
import tempfile

BASE_SHA = "8601ebd984103cee861426744028b27c75e247606a5decbef46bc8e60cece861"
PATCH_SHA = "5302e1ca504f1c7e24386c518587701e868f613ff6bfd7f67329452fe09749aa"
OUTPUT_SHA = "59c0aaf3febb85caf77045ca6dce6c6cfce09969805fd0217bbdbc9917ee5c48"


def verify(path, expected):
    digest = hashlib.sha256()
    with open(path, "rb") as stream:
        for block in iter(lambda: stream.read(1024 * 1024), b""):
            digest.update(block)
    actual = digest.hexdigest()
    if actual != expected:
        raise ValueError(f"{path}: SHA-256 mismatch: expected {expected}, got {actual}")


def main():
    if len(sys.argv) != 5:
        raise SystemExit("Usage: apply_patch.py STOCK.apk PATCH.zst ZSTD OUTPUT.apk")
    base, patch, zstd, output = sys.argv[1:]
    output = Path(output)
    verify(base, BASE_SHA)
    verify(patch, PATCH_SHA)
    output.parent.mkdir(parents=True, exist_ok=True)
    # Write to a temporary file so an interrupted or failed build cannot leave
    # a partially reconstructed APK at the genrule output path.
    with tempfile.TemporaryDirectory(prefix="miuicamera-cv-", dir=output.parent) as work:
        temporary = Path(work) / "MiuiCamera.apk"
        subprocess.run(
            [zstd, "-d", "-q", "-f", "-M512MB", "--patch-from=" + base,
             patch, "-o", str(temporary)], check=True)
        verify(temporary, OUTPUT_SHA)
        os.replace(temporary, output)


if __name__ == "__main__":
    main()
