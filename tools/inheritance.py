"""Resolve inherited members from the pinned Rich inventory."""


def inherited_members(api):
    classes = {}
    for module, items in api.items():
        for item in items:
            if item["kind"] == "ClassDef":
                cls = item["name"]
                classes[module + "." + cls] = (
                    [base.partition("[")[0] for base in item["bases"]],
                    {
                        member["name"][len(cls) + 1 :]
                        for member in items
                        if member["name"].startswith(cls + ".")
                    },
                )

    def inherited(name):
        parents, own = classes[name]
        result = {}
        for base in parents:
            candidates = [cls for cls in classes if cls.endswith("." + base)]
            if not candidates:
                continue
            local = name.rpartition(".")[0] + "." + base
            if len(candidates) != 1 and local not in candidates:
                raise RuntimeError(f"Ambiguous parent {base} for {name}")
            parent = local if local in candidates else candidates[0]
            result.update(inherited(parent))
            result.update({item: parent for item in classes[parent][1]})
        return {
            member: parent for member, parent in result.items() if member not in own
        }

    return {cls: inherited(cls) for cls in sorted(classes)}


def expanded_contract(api):
    result = {module: list(items) for module, items in api.items()}
    for cls, members in inherited_members(api).items():
        module, _, owner = cls.rpartition(".")
        for member, parent in sorted(members.items()):
            source, _, base = parent.rpartition(".")
            for entry in api[source]:
                if entry["name"] == f"{base}.{member}":
                    result[module].append({**entry, "name": f"{owner}.{member}"})
    return result
