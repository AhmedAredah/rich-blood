"""Capture the source contract, including overloads, descriptors and protocol hooks."""

import ast
import json
import sys
from pathlib import Path

root = Path(__file__).resolve().parents[1]
from project import pinned_reference

source = pinned_reference()


def dataclass_fields(node):
    """Read public and private constructor fields without importing the module."""
    for field in node.body:
        if not isinstance(field, ast.AnnAssign):
            continue
        value = field.value
        if isinstance(value, ast.Call) and ast.unparse(value.func) == "field":
            kwargs = {kw.arg: kw.value for kw in value.keywords}
            if "init" in kwargs and not ast.literal_eval(kwargs["init"]):
                continue
            if "default" in kwargs:
                value = kwargs["default"]
            elif "default_factory" not in kwargs:
                value = None
        result = ast.unparse(field.target) + ": " + ast.unparse(field.annotation)
        if value is not None:
            result += " = " + ast.unparse(value)
        yield result


def entries(nodes, prefix=""):
    for node in nodes:
        if isinstance(node, ast.If) and "__name__" in ast.unparse(node.test):
            continue
        if isinstance(node, (ast.If, ast.Try)):
            yield from entries(node.body + node.orelse, prefix)
            if isinstance(node, ast.Try):
                for handler in node.handlers:
                    yield from entries(handler.body, prefix)
        elif isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef, ast.ClassDef)):
            if (
                node.name.startswith("_")
                and not node.name.endswith("__")
                and node.name != "_repr_mimebundle_"
            ):
                continue
            name = prefix + node.name
            row = {
                "name": name,
                "kind": type(node).__name__,
                "decorators": list(map(ast.unparse, node.decorator_list)),
            }
            if isinstance(node, ast.ClassDef):
                yield dict(row, bases=list(map(ast.unparse, node.bases)))
                if any(ast.unparse(base) == "NamedTuple" for base in node.bases):
                    fields = [
                        ast.unparse(field)
                        for field in node.body
                        if isinstance(field, ast.AnnAssign)
                    ]
                    yield {
                        "name": name + ".__new__",
                        "kind": "NamedTupleConstructor",
                        "decorators": [],
                        "args": ", ".join(["cls", *fields]),
                        "returns": name,
                    }
                if any(
                    decorator.split("(")[0] == "dataclass"
                    for decorator in row["decorators"]
                ) and not any(
                    isinstance(child, ast.FunctionDef) and child.name == "__init__"
                    for child in node.body
                ):
                    yield {
                        "name": name + ".__init__",
                        "kind": "DataclassConstructor",
                        "decorators": [],
                        "args": ", ".join(["self", *dataclass_fields(node)]),
                        "returns": "None",
                    }
                yield from entries(node.body, name + ".")
            else:
                yield dict(
                    row,
                    args=ast.unparse(node.args),
                    returns=ast.unparse(node.returns) if node.returns else "",
                )
        elif isinstance(node, (ast.Assign, ast.AnnAssign)):
            for target in (
                node.targets if isinstance(node, ast.Assign) else [node.target]
            ):
                if isinstance(target, ast.Name) and not target.id.startswith("_"):
                    yield {
                        "name": prefix + target.id,
                        "kind": "field",
                        "declaration": ast.unparse(node),
                    }
        elif isinstance(node, ast.ImportFrom):
            for alias in node.names:
                if alias.asname == alias.name or (
                    node.module == "_extension" and node.level
                ):
                    yield {
                        "name": prefix + alias.name,
                        "kind": "export",
                        "declaration": ast.unparse(node),
                    }


inventory = {}
tasks = [
    "# Conversion checklist",
    "",
    "Each module requires a public API review and output or behavior tests. Generated data belongs to the module that consumes it.",
    "",
]
for path in sorted((source / "rich").rglob("*.py")):
    module = ".".join(path.relative_to(source).with_suffix("").parts).removesuffix(
        ".__init__"
    )
    body = ast.parse(path.read_text(encoding="utf-8")).body
    items = list(entries(body))
    names = {entry["name"] for entry in items}
    for node in body:
        if not isinstance(node, ast.Assign) or not any(
            isinstance(target, ast.Name) and target.id == "__all__"
            for target in node.targets
        ):
            continue
        exported = set(ast.literal_eval(node.value))
        for item in body:
            if isinstance(item, ast.ImportFrom):
                for alias in item.names:
                    public_name = alias.asname or alias.name
                    if public_name in exported - names:
                        items.append(
                            {
                                "name": public_name,
                                "kind": "export",
                                "declaration": ast.unparse(item),
                            }
                        )
                        names.add(public_name)
        missing = exported - names
        if missing:
            raise SystemExit(f"Missing explicit exports in {module}: {sorted(missing)}")
    inventory[module] = items
    noun = "declaration" if len(items) == 1 else "declarations"
    tasks.append(f"- [ ] `{module}` ({len(items)} {noun})")
for file, data in [
    ("api.json", json.dumps(inventory, indent=2, ensure_ascii=False)),
    ("MODULES.md", "\n".join(tasks)),
]:
    output = root / ("docs" if file == "MODULES.md" else "docs/reference") / file
    if "--check" in sys.argv:
        current = output.read_text(encoding="utf-8")
        if file == "MODULES.md":
            current = current.replace("[x]", "[ ]")
        if current != data + "\n":
            raise SystemExit(f"Stale inventory in {output}")
    else:
        if file == "MODULES.md" and output.exists():
            done = {
                line.split("`")[1]
                for line in output.read_text(encoding="utf-8").splitlines()
                if line.startswith("- [x]")
            }
            for module in done:
                data = data.replace(f"- [ ] `{module}`", f"- [x] `{module}`")
        output.write_text(data + "\n", encoding="utf-8", newline="\n")
print(len(inventory), "modules,", sum(map(len, inventory.values())), "declarations")
