# Rich for Blood

Format terminal output with styled text, tables, trees, progress bars, Markdown and syntax highlighting. This native Blood port targets [Rich 15.1.0](https://github.com/Textualize/rich) and runs without Python.

## Install

In an empty directory with Blood 0.0.26, create a workspace and pin Rich to its release tag.

```sh
git clone --depth 1 --branch v0.1.0 https://github.com/AhmedAredah/rich-blood.git rich
cp rich/package.lock .
mkdir app
echo 'Workspace { members: ["app", "rich"] }' > workspace.blood
echo 'Package { name: "app", entry: "app.main", deps: [Dep { name: "rich" }] }' > app/package.blood
```

Save the example as `app/main.blood` and run `blood run app.main`. For an existing workspace, [add Rich as a member](docs/DEVELOPMENT.md#local-workspace).

## Example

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

## Compatibility

See the [API mapping](docs/COMPATIBILITY.md) for differences from Python Rich. Full behavioral parity and native Windows console support remain unverified.

[Development and testing](docs/DEVELOPMENT.md) · [Module coverage](docs/MODULES.md) · [MIT license](LICENSE) · [Third-party notices](THIRD_PARTY_NOTICES)
