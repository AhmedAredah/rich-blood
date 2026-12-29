"""Build a separate application using the library and compare its stdout to Rich."""
import io
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

root = Path(__file__).resolve().parents[1]
reference = root.parent / "rich-python"
assert subprocess.check_output(["git", "rev-parse", "HEAD"], cwd=reference, text=True).strip() == (root / "UPSTREAM").read_text().strip()
sys.path.insert(0, str(reference))
from rich.console import Console
from rich.panel import Panel
from rich.table import Table

output = io.StringIO()
console = Console(file=output, width=28, color_system=None, highlight=False)
console.print("[bold]Welcome[/] :rocket:")
console.print(Panel.fit("Hello, 世界"))
table = Table("Name", "Value")
table.add_row("answer", "42")
console.print(table)
expected = output.getvalue()

with tempfile.TemporaryDirectory(prefix="rich-consumer-") as directory:
    workspace = Path(directory)
    library = workspace / "rich"
    library.mkdir()
    for source in root.glob("*.blood"):
        shutil.copyfile(source, library / source.name)
    shutil.copyfile(root / "package.lock", workspace / "package.lock")
    (workspace / "workspace.blood").write_text('Workspace { members: ["app", "rich"] }\n')
    app = workspace / "app"
    app.mkdir()
    (app / "package.blood").write_text('Package { name: "app", entry: "app.main", deps: [Dep { name: "rich" }] }\n')
    (app / "main.blood").write_text('''namespace app
pub fn main() needs { std.sys.Stdio } fails { std.sys.IoError,rich.errors.MarkupError } {
    let console = rich.console.Console.new()
    console.width = 28
    console.highlight = false
    console.print("[bold]Welcome[/] :rocket:")?
    console.print(rich.panel.Panel.fit("Hello, 世界"))?
    let table = rich.table.Table.new(["Name","Value"])
    table.add_row(["answer","42"])
    console.print(table)?
}
''')
    subprocess.run(["blood","build","app.main","-o","./demo"],cwd=workspace,check=True)
    actual = subprocess.check_output([workspace / "demo"],cwd=workspace,text=True)
    if actual != expected:
        import difflib
        raise SystemExit("".join(difflib.unified_diff(expected.splitlines(True),actual.splitlines(True),"Rich","Blood")))
    print(actual,end="")
