"""Regenerate reference artifacts in isolation, then verify the native package."""
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile

root = Path(__file__).resolve().parents[1]


def run(directory, *args):
    print("+", *args, flush=True)
    subprocess.run(args, cwd=directory, check=True)


def check_references():
    # All generators expect a sibling checkout of the pinned Python project.
    with tempfile.TemporaryDirectory(prefix="rich-review-") as work:
        base = Path(work)
        (base / "rich-python").symlink_to(root.parent / "rich-python", target_is_directory=True)
        copy = base / "rich"
        copy.mkdir()
        shutil.copytree(root / "tools", copy / "tools")
        for source in [*root.glob("*.blood"), root / "UPSTREAM", root / "api.json", root / "MODULES.md"]:
            shutil.copy2(source, copy)
        run(copy, sys.executable, "tools/inventory.py", "--check")
        for script in ("data", "fixtures", "renderer_fixtures", "export_fixtures", "review", "signatures"):
            run(copy, sys.executable, f"tools/{script}.py")
        changed = [p.name for p in copy.iterdir() if p.is_file()
                   and (not (root / p.name).exists() or p.read_bytes() != (root / p.name).read_bytes())]
        if changed:
            raise SystemExit("Stale generated files: " + ", ".join(sorted(changed)))


if __name__ == "__main__":
    check_references()
    if "--references-only" not in sys.argv:
        for command in ("check", "lint", "test"):
            run(root, "blood", command)
        for test in ("unicode_tables", "consumer", "windows_adapter"):
            run(root, sys.executable, f"tools/{test}.py")
