"""Audit parameter names and ordering independently of declaration coverage."""

import ast
import json
import re
from collections import Counter
from pathlib import Path

from contract import check_default, check_parameters
from inheritance import expanded_contract

root = Path(__file__).resolve().parents[1]
contract = json.loads((root / "docs/reference/api.json").read_text(encoding="utf-8"))
native = {}
implementations = []
services = set()
structs = {}
options = {}
fields = set()
defaults = {}
struct_defaults = {}
option_defaults = {}
default_rows = []
default_counts = Counter()


def compare_defaults(name, params, native_values):
    positional = params.posonlyargs + params.args
    sources = [(a.arg, d) for a, d in zip(positional[::-1], params.defaults[::-1])]
    sources.extend(
        (a.arg, d)
        for a, d in zip(params.kwonlyargs, params.kw_defaults)
        if d is not None
    )
    for key, node in sources:
        expected = ast.unparse(node)
        raw = native_values.get(key, "")
        if key not in native_values:
            status = "No named parameter"
        elif not raw:
            status = "Required in Blood"
        else:
            candidate = raw.strip()
            if candidate.startswith(".Some(") and candidate.endswith(")"):
                candidate = candidate[6:-1]
            candidate = {"true": "True", "false": "False", ".None": "None"}.get(
                candidate, candidate
            )
            try:
                left, right = ast.literal_eval(node), ast.literal_eval(candidate)
                status = (
                    "Matching literal"
                    if type(left) == type(right) and left == right
                    else "Different literal"
                )
            except (SyntaxError, ValueError):
                status = "Expression"
        check_default(name, key, status)
        default_counts[status] += 1
        if status != "Matching literal":
            row = (name, key, expected, raw or "—", status)
            default_rows.append(
                "| "
                + " | ".join("`" + item.replace("|", "&#124;") + "`" for item in row)
                + " |"
            )


for source in sorted((root / "src").rglob("*.blood")):
    struct = None
    for line in source.read_text(encoding="utf-8").splitlines():
        if line.startswith("namespace "):
            namespace = line.split()[1]
        if declaration := re.match(r"pub struct (\w+)", line):
            struct = namespace + "." + declaration[1]
            structs[struct] = []
            struct_defaults[struct] = {}
        if struct:
            for field in re.findall(r"\bpub (?:r#)?(\w+):", line):
                structs[struct].append(field)
                fields.add(struct + "." + field)
                field_text = re.split(
                    r",\s*pub | }$", line.split(field + ":", 1)[-1], maxsplit=1
                )[0]
                struct_defaults[struct][field] = field_text.partition("=")[2].strip()
            if line.startswith("}") or (
                line.startswith("pub struct ") and line.endswith("}")
            ):
                struct = None

for path in sorted((root / "src").rglob("*.blood")):
    namespace = owner = None
    for line in path.read_text(encoding="utf-8").splitlines():
        if line.startswith("namespace "):
            namespace = line.split()[1]
            owner = None
        if line.startswith("}"):
            owner = None
        if impl := re.match(r"impl(?:<.*?>)? ([\w.]+)(?:<.+?>)? for ([\w.]+)", line):
            implementations.append(
                tuple(
                    name if "." in name else f"{namespace}.{name}"
                    for name in impl.groups()
                )
            )
        if match := re.match(r"impl(?:<.*?>)? [\w.]+(?:<.+?>)? for ([\w.]+)", line):
            owner = match[1] if "." in match[1] else f"{namespace}.{match[1]}"
        elif match := re.match(r"pub (?:trait|service) (\w+)", line):
            owner = f"{namespace}.{match[1]}"
            if line.startswith("pub service "):
                services.add(owner)
        match = re.match(r"(pub |    )fn ([\w.#]+)(?:<.*?>)?\(", line)
        if not match:
            continue
        prefix = namespace if match[1] == "pub " else owner
        if not prefix:
            continue
        args = []
        values = {}
        types = []
        quoted = False
        start = match.end()
        depth = 0
        for index in range(start, len(line)):
            char = line[index]
            if char == '"' and line[index - 1] != "\\":
                quoted = not quoted
            if quoted:
                continue
            if depth == 0 and char in ",)":
                field = line[start:index].partition(":")[0].strip()
                if field:
                    types.append(
                        line[start:index].partition(":")[2].partition("=")[0].strip()
                    )
                    args.append(field.split()[-1].replace("r#", ""))
                    values[args[-1]] = line[start:index].partition("=")[2].strip()
                start = index + 1
                if char == ")":
                    break
            elif char in "(<[":
                depth += 1
            elif char in ")]>" and line[index - 1] != "-":
                depth -= 1
        key = prefix + "." + match[2].replace("r#", "")
        native[key] = args
        defaults[key] = values
        if types and args[-1] in {"config", "options", "settings", "changes"}:
            typename = types[-1].partition("<")[0]
            if "." not in typename:
                typename = namespace + "." + typename
            if typename in structs and not typename.endswith(".ConsoleOptions"):
                options[key] = structs[typename]
                option_defaults[key] = struct_defaults[typename]

# Trait methods with default bodies may be omitted by a concrete implementation.
for trait, receiver in implementations:
    for key in list(native):
        if key.startswith(trait + "."):
            method = receiver + key[len(trait) :]
            for mapping in (native, defaults, options, option_defaults):
                if key in mapping:
                    mapping.setdefault(method, mapping[key])
counts = Counter()
rows = []
for mod, entries in expanded_contract(contract).items():
    if mod.startswith("rich._"):
        continue
    for entry in entries:
        if "args" not in entry:
            continue
        name = mod + "." + entry["name"]
        key = (
            name.rsplit(".", 1)[0] + ".new"
            if name.endswith((".__init__", ".__new__"))
            else name
        )
        if any(d.endswith(".setter") for d in entry["decorators"]):
            owner, prop = key.rsplit(".", 1)
            if f"{owner}.set_{prop}" in native:
                key = f"{owner}.set_{prop}"
        params = ast.parse(f"def f({entry['args']}): pass").body[0].args
        names = [p.arg for p in params.posonlyargs + params.args]
        if params.vararg:
            names.append(params.vararg.arg)
        names += [p.arg for p in params.kwonlyargs]
        if params.kwarg:
            names.append(params.kwarg.arg)
        method = "." in entry["name"] and "staticmethod" not in entry["decorators"]
        receiver = (
            method and names and names[0] == "self" and not name.endswith(".__init__")
        )
        if method and names and names[0] in ("self", "cls"):
            names.pop(0)
        if key in fields and any(
            d == "property" or d.endswith(".setter") for d in entry["decorators"]
        ):
            status = "Field access"
            args = []
        elif key not in native:
            status = "No function"
            args = []
        else:
            args = native[key][
                int(bool(receiver) and key.rpartition(".")[0] not in services) :
            ]
            if key in options and args and args != names:
                args = args[:-1] + options[key]
                if args == names:
                    status = "Same names with labeled options"
                elif len(args) == len(names):
                    status = "Different names or order"
                else:
                    status = "Different count"
            elif args == names:
                status = "Same names"
            elif len(args) == len(names):
                status = "Different names or order"
            else:
                status = "Different count"
        native_values = {**defaults.get(key, {}), **option_defaults.get(key, {})}
        if (
            mod == "rich.prompt"
            and "overload" in entry["decorators"]
            and "default" not in names
            and "default" in args
            and [arg for arg in args if arg != "default"] == names
        ):
            if native_values.get("default") != ".None":
                raise SystemExit(
                    f"Prompt overload requires an optional default: {name}"
                )
            status = (
                "Positional default before stream"
                if name.endswith(".__call__")
                else "Overload covered by optional default"
            )
        check_parameters(
            name, names, args, status, structs["rich.console.ConsoleSettings"]
        )
        compare_defaults(name, params, native_values)
        counts[status] += 1
        if status != "Same names":

            def show(items):
                return ", ".join(f"`{item}`" for item in items) or "—"

            rows.append(f"| `{name}` | {show(names)} | {show(args)} | {status} |")

header = [
    "# Parameter review",
    "",
    "This comparison includes inherited Rich callables. It maps setters to set_ methods, retains all service parameters, removes method receivers and maps Python initializers to Blood companion constructors. It compares parameter spelling and order. Trailing option structs are expanded to public field names. An omitted-default prompt overload requires an optional default in Blood and the same remaining parameter names in order. For positional __call__ arguments, supply .None before an explicit stream. Field access identifies property names with a public field, without checking setter behavior. Struct literals, overloaded calls, defaults, keyword constraints, properties, types, effects and return behavior require separate review against api.json.",
    "",
    *[f"- {name} — {count}" for name, count in sorted(counts.items())],
    "",
    "| Callable | Python parameters | Blood parameters | Review |",
    "|---|---|---|---|",
]
(root / "docs/reference" / "SIGNATURES.md").write_text(
    "\n".join(header + rows) + "\n", encoding="utf-8", newline="\n"
)
print(dict(counts))

summary = [
    "# Parameter defaults",
    "",
    "Each Python default is compared with the Blood parameter or its labeled option. Overloads are counted separately. Matching literals have identical types and values after unwrapping an optional value. Expressions and alternative representations such as an empty style string for None need manual review. A required Blood argument can also indicate an overload or a typed context parameter.",
    "",
    *[f"- {name} — {count}" for name, count in sorted(default_counts.items())],
    "",
    "| Callable | Parameter | Python | Blood | Review |",
    "|---|---|---|---|---|",
]
(root / "docs/reference" / "DEFAULTS.md").write_text(
    "\n".join(summary + default_rows) + "\n", encoding="utf-8", newline="\n"
)
print(dict(default_counts))
