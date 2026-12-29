"""Compare every decoded Unicode interval and selector with the pinned package."""
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile

root = Path(__file__).resolve().parents[1]
reference = root.parent / "rich-python"
revision = subprocess.check_output(["git", "rev-parse", "HEAD"], cwd=reference, text=True).strip()
if revision != (root / "UPSTREAM").read_text().strip():
    raise SystemExit("Check out the pinned revision of rich-python")
sys.path.insert(0, str(reference))
from rich._unicode_data import VERSIONS, load

driver = r'''
namespace rich.audit
pub fn main() needs { std.sys.Stdio } fails { std.sys.IoError } {
    for version in rich.cells.unicode_versions() {
        let table = rich.cells.cell_table(version)
        let output = "${table.unicode_version}\n"
        for item in table.widths {
            let first = item.0
            let last = item.1
            let size = item.2
            output.push("$first $last $size\n")
        }
        output.push("selectors")
        for c in table.narrow_to_wide.chars() {
            let n = c.to_u64()
            output.push(" $n")
        }
        output.push("\n")
        std.sys.Stdio.write_out(output)?
    }
}
'''

with tempfile.TemporaryDirectory(prefix="rich-unicode-") as work:
    package = Path(work)
    (package / "package.blood").write_text('Package { name: "rich", version: "0.1.0" }\n')
    shutil.copyfile(root / "cells.blood", package / "cells.blood")
    source = (root / "data.blood").read_text().partition("namespace rich.emoji")[0]
    (package / "tables.blood").write_text(source)
    (package / "main.blood").write_text(driver)
    subprocess.run(["blood", "build", "rich.audit.main", "-o", "./audit"], cwd=package, check=True)
    lines = iter(subprocess.check_output(["./audit"], cwd=package, text=True).splitlines())

ranges = selectors = 0
for version in VERSIONS:
    table = load(version)
    assert next(lines) == version, version
    for index, expected in enumerate(table.widths):
        actual = tuple(map(int, next(lines).split()))
        assert actual == tuple(expected), (version, index, actual, expected)
        ranges += 1
    tag, *points = next(lines).split()
    assert tag == "selectors" and list(map(int, points)) == sorted(map(ord, table.narrow_to_wide)), version
    selectors += len(points)
assert next(lines, None) is None
print(f"Matched {len(VERSIONS)} versions, {ranges} intervals and {selectors} selector entries")
