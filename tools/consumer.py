"""Build a separate application using the library and compare its stdout to Rich."""

import io
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

root = Path(__file__).resolve().parents[1]
from project import pinned_reference

reference = pinned_reference()
sys.path.insert(0, str(reference))
from rich.console import Console
from rich.panel import Panel
from rich.table import Table
from rich.text import Text

output = io.StringIO()
console = Console(file=output, width=28, color_system=None, highlight=False)
console.print("[bold]Welcome[/] :rocket:")
console.print(Panel.fit("Hello, 世界"))
table = Table("Name", "Value")
table.add_row("answer", "42")
console.print(table)


class Message:
    def __rich__(self):
        return Text("nested conversion")


class Envelope:
    def __rich__(self):
        return Message()


console.print(Panel.fit(Envelope(), padding=0))
expected = output.getvalue()

with tempfile.TemporaryDirectory(prefix="rich-consumer-") as directory:
    workspace = Path(directory)
    library = workspace / "rich"
    from project import copy_library

    copy_library(library)
    shutil.copyfile(root / "package.lock", workspace / "package.lock")
    (workspace / "workspace.blood").write_text(
        'Workspace { members: ["app", "rich"] }\n', encoding="utf-8", newline="\n"
    )
    app = workspace / "app"
    app.mkdir()
    (app / "package.blood").write_text(
        'Package { name: "app", entry: "app.main", deps: [Dep { name: "rich" }] }\n',
        encoding="utf-8",
        newline="\n",
    )
    (app / "main.blood").write_text(
        """namespace app
@derive(rich.console.ConsoleRenderable)
pub struct Message {}
impl rich.console.RichCast<rich.text.Text> for Message {
    fn __rich__(value: Self) -> rich.text.Text { rich.text.Text.new("nested conversion") }
}
@derive(rich.console.ConsoleRenderable)
pub struct Envelope {}
impl rich.console.RichCast<Message> for Envelope {
    fn __rich__(value: Self) -> Message { Message {} }
}
pub fn main() needs { std.sys.Stdio } fails { std.sys.IoError, rich.errors.MarkupError, rich.errors.NotRenderableError } {
    let console = rich.console.Console.new(width: 28, highlight: false)
    console.print("[bold]Welcome[/] :rocket:")?
    console.print(rich.panel.Panel.fit("Hello, 世界"))?
    let table = rich.table.Table.new(["Name","Value"])
    table.add_row(["answer","42"])
    console.print(table)?
    console.print(rich.panel.Panel.fit(Envelope {},padding: [0]))?
}
""",
        encoding="utf-8",
        newline="\n",
    )
    subprocess.run(
        ["blood", "build", "app.main", "-o", "./demo"], cwd=workspace, check=True
    )
    actual = subprocess.check_output([workspace / "demo"], cwd=workspace, text=True)
    if actual != expected:
        import difflib

        raise SystemExit(
            "".join(
                difflib.unified_diff(
                    expected.splitlines(True), actual.splitlines(True), "Rich", "Blood"
                )
            )
        )
    print(actual, end="")
