"""Regenerate reference artifacts in isolation, then verify the native package."""
from pathlib import Path
import os
import shutil
from project import copy_library, pinned_reference
import subprocess
import sys
import tempfile

root = Path(__file__).resolve().parents[1]


def run(directory, *args):
    print("+", *args, flush=True)
    subprocess.run(args, cwd=directory, check=True)


def check_references():
    os.environ["RICH_REFERENCE"] = str(pinned_reference())
    with tempfile.TemporaryDirectory(prefix="rich-review-") as work:
        copy = Path(work) / "rich"
        copy_library(copy)
        shutil.copytree(root / "tools", copy / "tools", ignore=shutil.ignore_patterns("__pycache__"))
        (copy / "docs/reference").mkdir(parents=True)
        (copy / "tests/reference").mkdir(parents=True)
        for path in ("UPSTREAM", "docs/reference/api.json", "docs/MODULES.md"):
            shutil.copy2(root / path, copy / path)
        (copy / "src/generated/data.blood").unlink()
        run(copy, sys.executable, "tools/inventory.py", "--check")
        for script in ("data", "fixtures", "renderer_fixtures", "export_fixtures", "review", "signatures"):
            run(copy, sys.executable, f"tools/{script}.py")
        changed = []
        for directory in ("src/generated", "tests/reference", "docs/reference"):
            def artifacts(base):
                return {p.relative_to(base) for p in (base / directory).rglob("*") if p.is_file()}

            for path in artifacts(copy) | artifacts(root):
                if (not (copy / path).exists() or not (root / path).exists()
                        or (copy / path).read_bytes() != (root / path).read_bytes()):
                    changed.append(str(path))
        if changed:
            raise SystemExit("Stale generated files: " + ", ".join(sorted(changed)))


if __name__ == "__main__":
    check_references()
    if "--references-only" not in sys.argv:
        for command in ("check", "lint", "test"):
            run(root, "blood", command)
        for test in ("unicode_tables", "consumer", "windows_adapter"):
            run(root, sys.executable, f"tools/{test}.py")
