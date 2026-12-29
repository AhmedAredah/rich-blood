"""Compare native MIME output with Rich through a running local Jupyter kernel."""

import json
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

from jupyter_client.manager import start_new_kernel
from project import ROOT, copy_library, pinned_reference

sys.path.insert(0, str(pinned_reference()))
from rich.console import Console
from rich.jupyter import _render_segments

SOURCE = r"""namespace notebook
pub fn main() needs { std.sys.Stdio } fails { std.sys.IoError, rich.errors.MarkupError, rich.errors.NotRenderableError } {
    let sample = rich.text.Text.from_markup("[bold red]Hello, 界[/] & <data>")?
    let item = rich.jupyter.JupyterMixin<rich.text.Text> { renderable: sample }
    let data = provide { rich.ConfiguredConsole } {
        rich.reconfigure(width: 9,highlight: false,color_system: "")
        item._repr_mimebundle_()?
    }
    let plain = std.json.encode(data.lookup("text/plain") ?? "")
    let html = std.json.encode(data.lookup("text/html") ?? "")
    std.sys.Stdio.write_out("[$plain,$html]\n")?
}
"""


def publish(workspace, bundle):
    manager, client = start_new_kernel(cwd=str(workspace), startup_timeout=60)
    try:
        request = client.execute(
            "from IPython.display import display\ndisplay("
            + repr(bundle)
            + ", raw=True)"
        )
        displays = []
        while True:
            message = client.get_iopub_msg(timeout=30)
            if message["parent_header"].get("msg_id") != request:
                continue
            content = message["content"]
            kind = message["msg_type"]
            if kind == "error":
                raise RuntimeError(content["evalue"])
            if kind == "display_data":
                displays.append(content["data"])
            if kind == "status" and content["execution_state"] == "idle":
                return displays
    finally:
        client.stop_channels()
        manager.shutdown_kernel(now=True)


def main():
    console = Console(width=9, highlight=False, color_system=None)
    segments = list(console.render("[bold red]Hello, 界[/] & <data>"))
    expected = {
        "text/plain": console._render_buffer(segments),
        "text/html": _render_segments(segments),
    }
    with tempfile.TemporaryDirectory(prefix="rich-notebook-") as directory:
        workspace = Path(directory)
        copy_library(workspace / "rich")
        shutil.copyfile(ROOT / "package.lock", workspace / "package.lock")
        app = workspace / "notebook"
        app.mkdir()
        for file, source in [
            (
                workspace / "workspace.blood",
                'Workspace { members: ["notebook","rich"] }\n',
            ),
            (
                app / "package.blood",
                'Package { name: "notebook", entry: "notebook.main", deps: [Dep { name: "rich" }] }\n',
            ),
            (app / "main.blood", SOURCE),
        ]:
            file.write_text(source, encoding="utf-8", newline="\n")
        subprocess.run(
            ["blood", "build", "notebook.main", "-o", "./sample"],
            cwd=workspace,
            check=True,
        )
        plain, html = json.loads(
            subprocess.check_output([workspace / "sample"], cwd=workspace)
        )
        bundle = {"text/plain": plain, "text/html": html}
        if bundle != expected:
            raise SystemExit(f"Notebook mismatch {bundle!r} != {expected!r}")
        if publish(workspace, bundle) != [expected]:
            raise SystemExit("Notebook output differs from Rich")
        print("Jupyter published both native MIME representations unchanged")


if __name__ == "__main__":
    main()
