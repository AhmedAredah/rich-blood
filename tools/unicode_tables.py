"""Compare every decoded Unicode interval and selector with the pinned package."""

import json
import re
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

root = Path(__file__).resolve().parents[1]
from project import pinned_reference

reference = pinned_reference()
sys.path.insert(0, str(reference))
from rich._emoji_codes import EMOJI
from rich._spinners import SPINNERS
from rich._unicode_data import VERSIONS, load
from rich.default_styles import DEFAULT_STYLES

driver = r"""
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
    let names = rich._emoji_codes.EMOJI()
    let entries: Vec<str> = []
    for key in names.keys() {
        let value = names.lookup(key) ?? ""
        let rendered = rich.emoji.Emoji.new(key) ?? rich.emoji.Emoji { name: "", char: "" }
        entries.push(std.json.encode(key))
        entries.push(std.json.encode(value))
        entries.push(std.json.encode(rendered.char))
    }
    let codes = std.text.join(entries,"\n")
    std.sys.Stdio.write_out("$codes\n")?
    let animations = rich._spinners.SPINNERS()
    for key in animations.keys() {
        if animations.lookup(key) is .Some(animation) {
            let name = std.json.encode(key)
            let frames = std.json.encode(animation.frames)
            std.sys.Stdio.write_out("$name\n${animation.interval}\n$frames\n")?
        }
    }
    let styles = rich.default_styles.DEFAULT_STYLES()
    for key in styles.keys() {
        let name = std.json.encode(key)
        let value = std.json.encode(styles.lookup(key) ?? "")
        std.sys.Stdio.write_out("$name\n$value\n")?
    }
}
"""

with tempfile.TemporaryDirectory(prefix="rich-unicode-") as work:
    package = Path(work)
    (package / "package.blood").write_text(
        'Package { name: "rich", version: "0.1.0" }\n', encoding="utf-8", newline="\n"
    )
    shutil.copyfile(root / "src/text/cells.blood", package / "cells.blood")
    shutil.copyfile(root / "src/text/emoji.blood", package / "emoji.blood")
    namespaces = {
        "rich.cells",
        "rich.emoji",
        "rich._emoji_codes",
        "rich.spinner",
        "rich._spinners",
        "rich.default_styles",
    }
    sections = re.split(
        r"(?m)(?=^namespace )",
        (root / "src/generated/data.blood").read_text(encoding="utf-8"),
    )
    source = "".join(
        section
        for section in sections
        if section.splitlines()[0].removeprefix("namespace ") in namespaces
    )
    (package / "tables.blood").write_text(source, encoding="utf-8", newline="\n")
    (package / "main.blood").write_text(driver, encoding="utf-8", newline="\n")
    subprocess.run(
        ["blood", "build", "rich.audit.main", "-o", "./audit"], cwd=package, check=True
    )
    lines = iter(
        subprocess.check_output(["./audit"], cwd=package, text=True).splitlines()
    )

ranges = selectors = 0
for version in VERSIONS:
    table = load(version)
    if next(lines) != version:
        raise SystemExit(f"Unexpected Unicode version, expected {version}")
    for index, expected in enumerate(table.widths):
        actual = tuple(map(int, next(lines).split()))
        if actual != tuple(expected):
            raise SystemExit(
                f"Interval {index} of {version} yielded {actual}, expected {expected}"
            )
        ranges += 1
    tag, *points = next(lines).split()
    if tag != "selectors" or list(map(int, points)) != sorted(
        map(ord, table.narrow_to_wide)
    ):
        raise SystemExit(f"Variation selector mismatch for {version}")
    selectors += len(points)
codes = {}
for _ in EMOJI:
    key, stored, rendered = (json.loads(next(lines)) for _ in range(3))
    if stored != rendered:
        raise SystemExit(f"Emoji rendering mismatch for {key}")
    codes[key] = stored
if codes != EMOJI:
    raise SystemExit("Decoded emoji table differs from Rich")
animations = {}
for _ in SPINNERS:
    name = json.loads(next(lines))
    animations[name] = {"interval": int(next(lines)), "frames": json.loads(next(lines))}
if animations.keys() != SPINNERS.keys():
    raise SystemExit("Spinner names differ from Rich")
for name, spec in SPINNERS.items():
    if animations[name]["interval"] != spec["interval"]:
        raise SystemExit(f"Incorrect spinner interval for {name}")
    if animations[name]["frames"] != list(spec["frames"]):
        raise SystemExit(f"Incorrect spinner frames for {name}")
styles = {json.loads(next(lines)): json.loads(next(lines)) for _ in DEFAULT_STYLES}
if styles != {key: str(style) for key, style in DEFAULT_STYLES.items()}:
    raise SystemExit("Default styles differ from Rich")
if next(lines, None) is not None:
    raise SystemExit("Unexpected trailing data from native decoder")
print(
    f"Matched {len(codes)} emoji, {len(animations)} animation sequences and {len(styles)} styles"
)
print(
    f"Matched {len(VERSIONS)} versions, {ranges} intervals and {selectors} selector entries"
)
