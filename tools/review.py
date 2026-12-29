"""Compare declared source names with native declarations. Never infer behavioral parity."""

import json
import re
from pathlib import Path

root = Path(__file__).resolve().parents[1]
api = json.loads((root / "docs/reference" / "api.json").read_text(encoding="utf-8"))
declared = set()
for source in (root / "src").rglob("*.blood"):
    namespace = ""
    owner = None
    for line in source.read_text(encoding="utf-8").splitlines():
        if match := re.match(r"namespace (\S+)", line):
            namespace = match[1]
            owner = None
        if match := re.match(
            r"pub (fn|struct|enum|trait|service|const|type) ([\w.#]+)", line
        ):
            name = namespace + "." + match[2].replace("r#", "")
            declared.add(name)
            if match[1] in ("struct", "enum", "trait", "service"):
                owner, kind = name, match[1]
                line = line.partition("{")[2]
        elif match := re.match(r"impl(?:<.*?>)? [\w.]+(?:<.+?>)? for ([\w.]+)", line):
            owner = match[1]
            if "." not in owner:
                owner = namespace + "." + owner
            kind = "impl"
            line = line.partition("{")[2]
        if owner:
            if kind == "struct":
                fields = re.findall(r"\bpub (?:r#)?(\w+):", line)
            elif kind == "enum":
                fields = re.findall(r"(?:^|,)\s*(?:r#)?(\w+)", line)
            else:
                fields = re.findall(r"\bfn (?:r#)?(\w+)", line)
            declared.update(owner + "." + field for field in fields)
            if (
                line.startswith("}")
                or line.rstrip().endswith("}")
                and not line.startswith("    ")
            ):
                owner = None
result = {}
for module, items in api.items():
    missing = []
    matched = []
    for item in items:
        name = module + "." + item["name"]
        if name.endswith(".__init__"):
            name = name[:-8] + "new"
        (matched if name in declared else missing).append(item["name"])
    result[module] = {"names_found": matched, "needs_review": missing}
for internal, filename, title in [
    (False, "REVIEW.md", "Public name review"),
    (True, "INTERNAL.md", "Internal module review"),
]:
    report = [
        "# " + title,
        "",
        "Source declarations matched by spelling only. Properties, inheritance, constructors, defaults, generated methods and dynamic behavior still need manual review. See api.json for signatures.",
        "",
    ]
    if internal:
        report.extend(
            [
                "Private data modules may be compiled into lookup functions. See tools/data.py for Unicode tables, color palettes, emoji codes and spinner frames.",
                "",
            ]
        )
    report.extend(["| Module | Found | Unmatched |", "|---|---:|---|"])
    found = missing = 0
    for name, row in result.items():
        if name.startswith("rich._") != internal:
            continue
        found += len(row["names_found"])
        missing += len(row["needs_review"])
        unmatched = ", ".join("`" + s + "`" for s in row["needs_review"])
        report.append(f"| {name} | {len(row['names_found'])} | {unmatched} |")
    (root / "docs/reference" / filename).write_text(
        "\n".join(report) + "\n", encoding="utf-8", newline="\n"
    )
    print(title, found, "matched,", missing, "unmatched")
