# rich

A native Blood port of [Textualize Rich](https://github.com/Textualize/rich), in development. The reference is Rich 15.1.0. The Blood library uses no Python runtime dependency.

Run `blood test`, `blood check` and `blood lint` from this directory with Blood 0.0.26. See [the tasks](TASKS.md), [module coverage](MODULES.md) and [interface mapping](COMPATIBILITY.md) for status.

To regenerate reference data, clone Textualize/rich next to this repository as `rich-python`, check out the revision recorded in `UPSTREAM`, and install its Python dependencies. Run `python tools/inventory.py --check` to verify the source inventory and `python tools/data.py` to regenerate the data tables.

Rich's MIT notice is included in LICENSE. The Unicode tables are derived from Rich's wcwidth data.
