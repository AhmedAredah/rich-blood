"""Measure span rendering in an isolated native consumer and check the output."""

import shutil
import subprocess
import tempfile
from pathlib import Path

from project import ROOT, copy_library

PROGRAM = r"""namespace bench

pub fn main() needs { std.sys.Stdio } fails { std.sys.IoError } {
    let c = rich.console.Console.new()
    let sizes: Vec<u64> = [128,512,2048]
    for count in sizes {
        for overlap in [false,true] {
            let text = rich.text.Text.new(std.text.repeat("x界",count))
            for i in 0..count {
                let start = (2*(if overlap { count-1-i } else { i })).to_i64()
                text.spans.push(rich.text.Span { start, end: start+1, style: "bold" })
            }
            if overlap { text.spans.push(rich.text.Span { start: 0, end: text.len(), style: "red" }) }
            let timings: Vec<u64> = []
            for trial in 0..10 {
                let start = std.perf.now_ns()
                let runs = c.render_spans(text)
                let elapsed = std.perf.now_ns()-start
                if trial > 0 { timings.push(elapsed) }
                assert runs.len() == count*2
                let first = if overlap { "bold red" } else { "bold" }
                let second = if overlap { "red" } else { "" }
                for i in 0..count {
                    assert runs[2*i].text == "x" && runs[2*i].style == first
                    assert runs[2*i+1].text == "界" && runs[2*i+1].style == second
                }
            }
            timings.sort()
            let mode = if overlap { "reverse with overlap" } else { "disjoint" }
            std.sys.Stdio.write_out("$count pairs ($mode), median ${timings[4]} ns\n")?
        }
    }
}
"""

with tempfile.TemporaryDirectory(prefix="rich-benchmark-") as directory:
    workspace = Path(directory)
    copy_library(workspace / "rich")
    shutil.copyfile(ROOT / "package.lock", workspace / "package.lock")
    (workspace / "workspace.blood").write_text(
        'Workspace { members: ["bench", "rich"] }\n', encoding="utf-8", newline="\n"
    )
    app = workspace / "bench"
    app.mkdir()
    (app / "package.blood").write_text(
        'Package { name: "bench", entry: "bench.main", deps: [Dep { name: "rich" }] }\n',
        encoding="utf-8",
        newline="\n",
    )
    (app / "main.blood").write_text(PROGRAM, encoding="utf-8", newline="\n")
    subprocess.run(
        ["blood", "build", "bench.main", "-o", "./measure"], cwd=workspace, check=True
    )
    subprocess.run([workspace / "measure"], cwd=workspace, check=True)
