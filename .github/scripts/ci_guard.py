#!/usr/bin/env python3
"""Lightweight security, forbidden-file, and syntax guard for CI and local checks."""

import json
from pathlib import Path
import py_compile
import re
import subprocess
import sys


FORBIDDEN_PATH_RE = re.compile(
    r"(^|/)\.env($|\.(?!example$))|\.(pem|key|p12|pfx)$|(^|/)node_modules(/|$)",
    re.IGNORECASE,
)

SECRET_PATTERNS = [
    ("MongoDB URI", re.compile(r"mongodb\+srv://")),
    ("Private key block", re.compile(r"BEGIN (?:RSA )?PRIVATE KEY")),
    ("Alchemy API key", re.compile(r"alchemy\.com/v2/(?!YOUR_RPC_API_KEY\b)[A-Za-z0-9_-]{16,}")),
    ("Google API key", re.compile(r"AIza[0-9A-Za-z_-]{20,}")),
]

SKIP_EXTENSIONS = {".pdf", ".png", ".jpg", ".jpeg", ".gif", ".svg", ".ico", ".zip", ".rar"}
SKIP_PATHS = {".github/scripts/ci_guard.py"}
PACKAGE_MANIFESTS = [
    "backend/package.json",
    "dapp/package.json",
    "edge/package.json",
    "frontend/package.json",
]


def check_files_and_secrets() -> list[str]:
    files = subprocess.check_output(["git", "ls-files"], text=True).splitlines()
    errors: list[str] = []

    for path in files:
        if FORBIDDEN_PATH_RE.search(path):
            errors.append(f"Forbidden tracked file: {path}")

    for path in files:
        if path in SKIP_PATHS or path.endswith("package-lock.json"):
            continue
        if Path(path).suffix.lower() in SKIP_EXTENSIONS:
            continue
        try:
            content = Path(path).read_text(encoding="utf-8", errors="ignore")
        except OSError:
            continue
        for label, pattern in SECRET_PATTERNS:
            if pattern.search(content):
                errors.append(f"Potential {label} found in: {path}")

    if not errors:
        print(f"Security scan passed across {len(files)} tracked files.")
    return errors


def check_syntax() -> list[str]:
    errors: list[str] = []
    js_files = sorted(
        list(Path("backend").rglob("*.js")) + list(Path("edge").rglob("*.js"))
    )
    js_files = [p for p in js_files if "node_modules" not in p.parts]

    for js_file in js_files:
        proc = subprocess.run(
            ["node", "--check", str(js_file)],
            capture_output=True,
            text=True,
        )
        if proc.returncode != 0:
            errors.append(f"JS syntax error in {js_file}: {proc.stderr.strip()}")
    if not any(e.startswith("JS syntax error") for e in errors):
        print(f"JS syntax check passed across {len(js_files)} files.")

    relay_script = Path("edge/relay_control.py")
    if relay_script.exists():
        try:
            py_compile.compile(str(relay_script), doraise=True)
            print("Python syntax check passed for edge/relay_control.py.")
        except py_compile.PyCompileError as exc:
            errors.append(f"Python syntax error in {relay_script}: {exc}")

    for manifest in PACKAGE_MANIFESTS:
        manifest_path = Path(manifest)
        if not manifest_path.exists():
            continue
        try:
            json.loads(manifest_path.read_text(encoding="utf-8"))
        except json.JSONDecodeError as exc:
            errors.append(f"Invalid JSON in {manifest}: {exc}")
    if not any(e.startswith("Invalid JSON") for e in errors):
        print(f"Manifest JSON validation passed for {len(PACKAGE_MANIFESTS)} files.")

    return errors


def main() -> int:
    errors = check_files_and_secrets() + check_syntax()
    if errors:
        for err in errors:
            print(f"::error::{err}", file=sys.stderr)
        return 1
    print("CI Guard passed.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
