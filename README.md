# rich

A native Blood port of [Textualize Rich](https://github.com/Textualize/rich), in development. The reference is Rich 15.1.0. The Blood library uses no Python runtime dependency.

Run `blood test`, `blood check` and `blood lint` from this directory with Blood 0.0.26. See [the tasks](TASKS.md), [module coverage](MODULES.md) and [interface mapping](COMPATIBILITY.md) for status.

To regenerate reference data, clone Textualize/rich next to this repository as `rich-python`, check out the revision recorded in `UPSTREAM`, and install its Python dependencies. Run `python tools/inventory.py --check` to verify the source inventory and `python tools/data.py` to regenerate the data tables.

Rich's MIT notice is included in LICENSE. The Unicode tables are derived from Rich's wcwidth data.

## Using the package

Add this package to a Blood workspace as a member named `rich`. Declare `Dep { name: "rich" }` in the application package. The consumer test in [tools/consumer.py](tools/consumer.py) builds an isolated workspace with both members.

```blood
namespace app
pub fn main() needs { std.sys.Stdio } fails { std.sys.IoError, rich.errors.MarkupError } {
    let console = rich.console.Console.new(width: 28, highlight: false)
    console.print("[bold]Welcome[/] :rocket:")?
    console.print(rich.panel.Panel.fit("Hello, 世界"))?
    let table = rich.table.Table.new(["Name", "Value"])
    table.add_row(["answer", "42"])
    console.print(table)?
}
```

## Review workflow

Run `python tools/review.py` and `python tools/signatures.py` to update the [name](REVIEW.md) and [parameter](SIGNATURES.md) comparisons. Regenerate Python reference cases with `python tools/fixtures.py`, `python tools/renderer_fixtures.py` and `python tools/export_fixtures.py`. Run `blood test` to check native behavior against the committed fixtures. Run `python tools/consumer.py` to build and compare the sample application.
