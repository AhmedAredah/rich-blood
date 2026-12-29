"""Audit parameter names and ordering independently of declaration coverage."""
import ast
from collections import Counter
import json
from pathlib import Path
import re

root = Path(__file__).resolve().parents[1]
contract = json.loads((root / "api.json").read_text())
native = {}
for path in sorted(root.glob("*.blood")):
    namespace = owner = None
    for line in path.read_text().splitlines():
        if line.startswith("namespace "):
            namespace = line.split()[1]
            owner = None
        if line.startswith("}"):
            owner = None
        if match := re.match(r"impl(?:<.*?>)? [\w.]+ for ([\w.]+)",line):
            owner = match[1] if "." in match[1] else f"{namespace}.{match[1]}"
        elif match := re.match(r"pub (?:trait|service) (\w+)",line):
            owner = f"{namespace}.{match[1]}"
        match = re.match(r"(pub |    )fn ([\w.#]+)(?:<.*?>)?\(",line)
        if not match:
            continue
        prefix = namespace if match[1] == "pub " else owner
        if not prefix:
            continue
        args = []
        start = match.end()
        depth = 0
        for index in range(start,len(line)):
            char = line[index]
            if depth == 0 and char in ",)":
                field = line[start:index].partition(":")[0].strip()
                if field:
                    args.append(field.split()[-1].replace("r#",""))
                start = index + 1
                if char == ")":
                    break
            elif char in "(<[":
                depth += 1
            elif char in ")]>" and line[index-1] != "-":
                depth -= 1
        native[prefix+"."+match[2].replace("r#","")] = args

counts = Counter()
rows = []
for mod,entries in contract.items():
    if mod.startswith("rich._"):
        continue
    for entry in entries:
        if "args" not in entry:
            continue
        name = mod + "." + entry["name"]
        key = name.removesuffix("__init__")+"new" if name.endswith(".__init__") else name
        params = ast.parse(f'def f({entry["args"]}): pass').body[0].args
        names = [p.arg for p in params.posonlyargs + params.args]
        if params.vararg: names.append(params.vararg.arg)
        names += [p.arg for p in params.kwonlyargs]
        if params.kwarg: names.append(params.kwarg.arg)
        receiver = names and names[0] == "self" and not name.endswith(".__init__")
        if names and names[0] in ("self","cls"): names.pop(0)
        if key not in native:
            status = "No function"
            args = []
        else:
            args = native[key][int(bool(receiver)):]
            if args == names:
                status = "Same names"
            elif len(args) == len(names):
                status = "Different names or order"
            else:
                status = "Different count"
        counts[status] += 1
        if status != "Same names":
            def show(items):
                return ", ".join(f"`{item}`" for item in items) or "—"
            rows.append(f"| `{name}` | {show(names)} | {show(args)} | {status} |")

header = ["# Parameter review","",
    "This comparison removes receivers and maps Python initializers to Blood companion constructors. It compares parameter spelling and order. Struct literals, overloaded calls, defaults, keyword constraints, properties, types, effects and return behavior require separate review against api.json.",
    "", *[f"- {name} — {count}" for name,count in sorted(counts.items())], "",
    "| Callable | Python parameters | Blood parameters | Review |",
    "|---|---|---|---|"]
(root/"SIGNATURES.md").write_text("\n".join(header+rows)+"\n")
print(dict(counts))
