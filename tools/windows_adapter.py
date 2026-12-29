"""Check the opt-in Win32 package without enabling FFI in the main library."""

import os
import re
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

from project import ROOT as root
from project import copy_library

TARGET = "x86_64-pc-windows-msvc"
PROBE = """namespace probe
pub fn main() fails { rich._win32_console.LegacyWindowsError } {
    provide { rich_win32.Kernel, rich_win32.Native } {
        let h = rich._win32_console.GetStdHandle()?
        let _ = rich._win32_console.GetConsoleMode(h)?
        let _ = rich._win32_console.GetConsoleScreenBufferInfo(h)?
        let p = rich._win32_console.WindowsCoordinates { row: 0, col: 0 }
        let _ = rich._win32_console.FillConsoleOutputCharacter(h, " ", 1, p)?
        let _ = rich._win32_console.FillConsoleOutputAttribute(h, 7, 1, p)?
        let _ = rich._win32_console.SetConsoleTextAttribute(h, 7)?
        let _ = rich._win32_console.SetConsoleCursorPosition(h, p)?
        let info = rich._win32_console.Win32.cursor(h)?
        rich._win32_console.Win32.set_cursor(h, info)?
        rich._win32_console.Win32.title("probe")?
    }
}
"""


# The cross-compilation probe calls every operation and must never run.
# Native runs inspect the attached console without writing or moving its cursor.
READ_ONLY_PROBE = """namespace probe
pub fn main() fails { rich._win32_console.LegacyWindowsError } {
    provide { rich_win32.Kernel, rich_win32.Native } {
        let term = rich._win32_console.LegacyWindowsTerm.new()?
        let _ = rich._win32_console.GetConsoleMode(term.handle)?
        let size = term.screen_size()?
        let point = term.cursor_position()?
        let cursor = rich._win32_console.Win32.cursor(term.handle)?
        assert size.row > 0 && size.col > 0
        assert point.row >= 0 && point.row < size.row
        assert point.col >= 0 && point.col < size.col
        assert cursor.dwSize > 0
    }
}
"""


def prepare_probe(workspace, source):
    probe = workspace / "probe"
    probe.mkdir(exist_ok=True)
    (workspace / "workspace.blood").write_text(
        'Workspace { members: ["probe", "rich", "rich_win32"] }\n', encoding="utf-8"
    )
    (probe / "package.blood").write_text(
        'Package { name: "probe", entry: "probe.main", deps: [Dep { name: "rich" }, Dep { name: "rich_win32", allow_ffi: true }] }\n',
        encoding="utf-8",
    )
    (probe / "main.blood").write_text(source, encoding="utf-8")


def native_check(workspace):
    prepare_probe(workspace, READ_ONLY_PROBE)
    subprocess.run(["blood", "check"], cwd=workspace, check=True)
    if os.name == "nt" and sys.stdout.isatty():
        executable = workspace / "console-check.exe"
        subprocess.run(
            ["blood", "build", "probe.main", "-o", executable],
            cwd=workspace,
            check=True,
        )
        subprocess.run([executable], cwd=workspace, check=True)
        print("Verified the attached Windows console")
    else:
        print("Native console probe requires a Windows TTY. Type check passed.")


def cross_check(workspace):
    prepare_probe(workspace, PROBE)
    subprocess.run(
        [
            "blood",
            "build",
            "probe.main",
            "--target",
            TARGET,
            "--emit",
            "ir",
            "-o",
            "probe.ll",
        ],
        cwd=workspace,
        check=True,
    )
    manifest = (workspace / "rich_win32/package.blood").read_text(encoding="utf-8")
    expected = set(re.findall(r'"([A-Z]\w+)"', manifest))
    if len(expected) != 10:
        raise SystemExit("Unexpected Kernel32 manifest")
    calls = set()
    shards = sorted((workspace / "probe.ll").glob("*.ll"))
    for shard in shards:
        ir = shard.read_text(encoding="utf-8")
        if f'target triple = "{TARGET}"' not in ir:
            raise SystemExit(f"Unexpected target in {shard.name}")
        calls.update(re.findall(r"\bcall [^@\n]*@(\w+)\(", ir))
        obj = shard.with_suffix(".obj")
        subprocess.run(["clang", "-target", TARGET, "-c", shard, "-o", obj], check=True)
        if obj.read_bytes()[:2] != bytes.fromhex("6486"):
            raise SystemExit(f"Expected AMD64 COFF object for {shard.name}")
    if missing := expected - calls:
        raise SystemExit(f"Missing Windows calls: {sorted(missing)}")
    print(
        f"Verified {len(expected)} Kernel32 calls in {len(shards)} Windows object inputs"
    )


with tempfile.TemporaryDirectory(prefix="rich-win32-") as directory:
    workspace = Path(directory)
    library = workspace / "rich"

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
    native_check(workspace)
    if "--cross" in sys.argv:
        cross_check(workspace)
