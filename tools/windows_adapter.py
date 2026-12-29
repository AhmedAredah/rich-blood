"""Check the opt-in Win32 package without enabling FFI in the main library."""

import shutil
import subprocess
import tempfile
from pathlib import Path

root = Path(__file__).resolve().parents[1]
with tempfile.TemporaryDirectory(prefix="rich-win32-") as directory:
    workspace = Path(directory)
    library = workspace / "rich"
    from project import copy_library

    copy_library(library)
    shutil.copytree(root / "adapters/win32", workspace / "rich_win32")
    shutil.copyfile(root / "package.lock", workspace / "package.lock")
    (workspace / "workspace.blood").write_text(
        'Workspace { members: ["rich", "rich_win32"] }\n',
        encoding="utf-8",
        newline="\n",
    )
    subprocess.run(["blood", "check"], cwd=workspace, check=True)
    subprocess.run(["blood", "test", "rich_win32"], cwd=workspace, check=True)
