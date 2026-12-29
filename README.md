# rich

A native Blood port of [Textualize Rich](https://github.com/Textualize/rich), in development. The reference is Rich 15.1.0. The Blood library uses no Python runtime dependency.

Run `blood check`, `blood lint` and `blood test --engine native` from this directory with Blood 0.0.26. The background display tests need native thread support. See [the tasks](docs/TASKS.md), [module coverage](docs/MODULES.md) and [interface mapping](docs/COMPATIBILITY.md) for status.

Use CPython 3.14 to regenerate all reference data. The inspection fixtures depend on its built-in documentation and member lists, and the Unicode tables use its Unicode 16.0 character categories. Clone Textualize/rich next to this repository as `rich-python`, check out the revision recorded in `UPSTREAM`, and install the tested dependencies with `python -m pip install pygments==2.21.0 markdown-it-py==4.2.0 mdurl==0.1.2`. Set `RICH_REFERENCE` to use another clean checkout. Run `python tools/inventory.py --check` to verify the source inventory and run `python tools/data.py` and `python tools/lexers.py` to regenerate the data tables and lexer fixtures.

Rich's MIT notice is included in LICENSE. Built-in inspection metadata comes from [CPython 3.14](PYTHON-LICENSE.txt). The width tables come from Rich's wcwidth data. Named character escapes use Unicode 16 names and aliases under [Unicode License v3](UNICODE-LICENSE.txt).

## Using the package

With Git access to the private repository, run this command in a Blood application. Blood records the resolved commit in `package.lock`. The `Stdio` grant permits console input and output.

```sh
blood pkg add github:AhmedAredah/rich-blood --name rich --branch main --caps Stdio
```

For local development, add this package to a Blood workspace as a member named `rich`. Declare `Dep { name: "rich" }` in the application package. For a fresh workspace, place this checkout under `rich/`, copy `rich/package.lock` to the workspace root and create these files.

- `workspace.blood` contains `Workspace { members: ["app", "rich"] }`.
- `app/package.blood` contains `Package { name: "app", entry: "app.main", deps: [Dep { name: "rich" }] }`.
- `app/main.blood` contains the example below.

The consumer test in [tools/consumer.py](tools/consumer.py) builds an isolated workspace with both members. It passes a custom type with two nested conversions to a panel, exercises all five prompt types and reads two answers from a single input pipe. See [conversion and type inspection](docs/COMPATIBILITY.md#conversion-and-type-inspection) for the derive syntax.

```blood
namespace app
pub fn main() needs { std.sys.Stdio } fails { std.sys.IoError, rich.errors.MarkupError, rich.errors.NotRenderableError, rich.errors.MissingStyle } {
    let console = rich.console.Console.new(width: 28, highlight: false)
    console.print("[bold]Welcome[/] :rocket:")?
    console.print(rich.panel.Panel.fit("Hello, World! 🌍"))?
    let table = rich.table.Table.new(["Name", "Value"])
    table.add_row(["answer", "42"])
    console.print(table)?
}
```

## Review workflow

For a full local review, run `python tools/verify.py`. It regenerates data, reference output and API reports in a temporary directory, checks for drift, then runs the compiler, linter, native tests and isolated application builds. Use `--references-only` to check the generated files without compiling.

The lint configuration allows `unwired_export` because library operations can be called exclusively by downstream applications. The public API inventory and consumer tests cover exports separately. All other lint rules retain their default settings.

Run `python tools/unicode_tables.py` to compare the complete decoded Unicode data with Python. This builds a separate Blood package using the production decoder and the packed data, then checks every interval and variation selector in version order. It also compares every emoji lookup, spinner interval and frame, and default style, plus the 50 built-in syntax palettes.

The API checks enforce the mappings in [tools/contract.py](tools/contract.py). A missing public or inherited declaration, reordered shared parameters, or a new required argument fails verification even after regenerating the reports. Document unavoidable language differences in [the interface mapping](docs/COMPATIBILITY.md) and test the corresponding Blood usage.

Run `python tools/review.py` and `python tools/signatures.py` to update the [declared name](docs/reference/REVIEW.md), [inherited name](docs/reference/INHERITED.md) and [parameter](docs/reference/SIGNATURES.md) comparisons, including the [default-value review](docs/reference/DEFAULTS.md). Regenerate Python reference cases with `python tools/fixtures.py`, `python tools/renderer_fixtures.py` and `python tools/export_fixtures.py`. Run `python tools/consumer.py` to build and compare the sample application.

## Command-line tools

Build the command dispatcher with `blood build rich.commands.main -o ./rich-cli`. It takes a module name followed by that module's arguments. You can also build an individual command, for example `blood build rich.syntax.main -o ./rich-syntax`.

```sh
printf '%s\n' '{"name":"Rich"}' | ./rich-cli json - --indent 4
./rich-cli markdown README.md --width 80 --hyperlinks
./rich-cli syntax tools/data.py --line-numbers --highlight-line 12
./rich-cli default_styles --html > styles.html
./rich-cli emoji emoji.html
./rich-cli diagnose
```

Use `-` for standard input with JSON, Markdown or syntax. Run a command with `--help` to see the flags supported by the Blood argument parser. Diagnostics report the current environment. Run `python tools/commands.py` to build and compare the native commands against the pinned checkout. Add `--standalone` to build each entry point separately.

## Terminal demo

Build the feature card with `blood build rich.demo.main -o ./rich-demo` and run `./rich-demo`. The demo combines nested tables, styled Unicode text, a color gradient, Markdown, syntax and pretty printing. The public card constructor is `rich.__main__.make_test_card()`.

## Legacy Windows consoles

The optional package in [adapters/win32](adapters/win32) binds the legacy Windows console operations to Kernel32. Add it to the workspace as `rich_win32`, alongside `rich`. An application using this adapter declares `Dep { name: "rich_win32", allow_ffi: true }`. Provide `rich_win32.Kernel` and `rich_win32.Native` at the application entry point for calls to `rich._win32_console.LegacyWindowsTerm` and `rich._windows_renderer.legacy_windows_render`. The ordinary Rich dependency needs no FFI permission.

For automatic dispatch in a Windows application, declare `needs { std.sys.Stdio, std.sys.Env, std.sys.Tty }` and use the following inside the provider scope. The adapter checks the destination handle, writes ANSI for virtual terminals, translates segments to Kernel32 calls on legacy consoles and strips styling and controls when redirected. The caller owns the segment buffer. The adapter writes it directly, outside console recording and capture.

```blood
let console = rich.console.Console.from_environment()
let segments = console.render(rich.text.Text.new("Ready", "bold green"))?
rich._windows_renderer.windows_render(segments,console)?
```

Run `python tools/windows_adapter.py` to type-check the two packages in a separate workspace and exercise the adapter tests. On Linux these tests check coordinate packing and the unsupported-platform error. With Clang installed, add `--cross` to compile a consumer for x86-64 Windows, check all ten Kernel32 calls in the emitted IR and assemble the Windows object files. The cross-compilation probe is never executed. On Windows with an attached terminal, the same tool builds and runs a separate read-only probe of console mode, screen geometry and cursor information. Other platforms type-check that probe. The main test suite also checks rendering against a simulated 80-column console.

## Source layout

The package manifest is at the repository root. Library code lives under [src](src), with the generated data in [src/generated](src/generated). Small unit tests live beside the implementation. The differential cases under [tests/reference](tests/reference) come from the pinned Python package. The optional Windows adapter has its own manifest. The [reference reports](docs/reference) record declarations and parameter differences separately from the behavioral checklist.

Run `ruff check tools` and `ruff format --check tools` for the Python tooling. Run `python tools/benchmark.py` to build an isolated consumer and measure disjoint and overlapping styles on Unicode text. The benchmark checks segment boundaries, style precedence, multiline splitting and dense syntax highlighting, warms up once and reports the median of nine runs for each size.

## Notebook integration

Install `ipykernel` and `jupyter-client` alongside the reference dependencies and run `python tools/notebook.py`, or include it in the full suite with `python tools/verify.py --notebook`. The test builds a separate Blood application, compares its plain text and HTML at nine columns with Rich, and checks that a local IPython kernel publishes both representations unchanged. It does not exercise a browser frontend.
