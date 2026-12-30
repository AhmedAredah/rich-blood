"""Package and reference paths shared by the verification tools."""

import os
import shutil
import subprocess
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def pinned_reference():
    path = Path(os.environ.get("RICH_REFERENCE", ROOT.parent / "rich-python")).resolve()

    def git(*args):
        return subprocess.check_output(["git", *args], cwd=path, text=True).strip()

    if (
        git("rev-parse", "HEAD")
        != (ROOT / "UPSTREAM").read_text(encoding="utf-8").strip()
    ):
        raise SystemExit("Check out the Rich revision recorded in UPSTREAM")
    if git(
        "status",
        "--porcelain",
        "--untracked-files=all",
        "--",
        "rich",
        "tests/test_ansi.py",
        "tests/test_markdown.py",
        "tests/test_syntax.py",
        "tests/test_cells.py",
        "tests/test_columns.py",
        "tests/test_segment.py",
    ):
        raise SystemExit(
            f"Modified or untracked reference sources under {path / 'rich'}"
        )
    return path


def copy_library(destination):
    destination.mkdir()
    shutil.copy2(ROOT / "package.blood", destination)
    shutil.copytree(ROOT / "src", destination / "src")
