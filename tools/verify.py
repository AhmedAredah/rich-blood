"""Regenerate reference artifacts in isolation, then verify the native package."""

import base64
import gzip
import os
import re
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

from project import copy_library, pinned_reference

root = Path(__file__).resolve().parents[1]


def run(directory, *args):
    print("+", *args, flush=True)
    subprocess.run(args, cwd=directory, check=True)


def artifacts(base, directory):
    return {p.relative_to(base) for p in (base / directory).rglob("*") if p.is_file()}


def artifact_bytes(path):
    content = path.read_bytes()
    if path.name != "unicode_names.blood":
        return content

    # Valid compressors can choose different encodings for identical tables.
    def unpack(match):
        data = gzip.decompress(base64.b64decode(match[1], validate=True))
        if len(data) > 16384:
            raise ValueError("Unicode name block exceeds the decoder limit")
        return data

    return re.sub(rb'(?m)^ +"(H4sI[A-Za-z0-9+/=]+)"$', unpack, content)


def check_references():
    os.environ["RICH_REFERENCE"] = str(pinned_reference())
    with tempfile.TemporaryDirectory(prefix="rich-review-") as work:
        copy = Path(work) / "rich"
        copy_library(copy)
        shutil.copytree(
            root / "tools", copy / "tools", ignore=shutil.ignore_patterns("__pycache__")
        )
        (copy / "docs/reference").mkdir(parents=True)
        (copy / "tests/reference").mkdir(parents=True)
        for path in ("UPSTREAM", "docs/reference/api.json", "docs/MODULES.md"):
            shutil.copy2(root / path, copy / path)
        shutil.rmtree(copy / "src/generated")
        (copy / "src/generated").mkdir()
        run(copy, sys.executable, "tools/inventory.py", "--check")
        for script in (
            "data",
            "lexers",
            "fixtures",
            "renderer_fixtures",
            "export_fixtures",
            "review",
            "signatures",
        ):
            run(copy, sys.executable, f"tools/{script}.py")
        changed = []
        for directory in ("src/generated", "tests/reference", "docs/reference"):
            for path in artifacts(copy, directory) | artifacts(root, directory):
                if (
                    not (copy / path).exists()
                    or not (root / path).exists()
                    or artifact_bytes(copy / path) != artifact_bytes(root / path)
                ):
                    changed.append(str(path))
        if changed:
            raise SystemExit("Stale generated files: " + ", ".join(sorted(changed)))


if __name__ == "__main__":
    check_references()
    if "--references-only" not in sys.argv:
        for command in ("check", "lint"):
            run(root, "blood", command)
        run(root, "blood", "test", "--engine", "native")
        for test in (
            "unicode_tables",
            "consumer",
            "fetched",
            "commands",
            "windows_adapter",
        ):
            run(root, sys.executable, f"tools/{test}.py")
        if "--notebook" in sys.argv:
            run(root, sys.executable, "tools/notebook.py")
