"""Measure span rendering in an isolated native consumer and check the output."""

import shutil
import subprocess
import tempfile
from pathlib import Path

from project import ROOT, copy_library

PROGRAM = r"""namespace bench

pub fn main() needs { std.sys.Stdio } fails { std.sys.IoError } {
    let c = rich.console.Console.new()
    for base in ["abcdefgh","─┼─┼─┼─┼","αβγδηθ","aＢb😀","©️❤️"] {
        let text = std.text.repeat(base,1024)
        let size = rich.cells.cell_len(text)
        let half = std.text.repeat(base,512)
        let times: Vec<u64> = []
        for trial in 0..21 {
            let begin = std.perf.now_ns()
            let split = rich.cells.split_text(text,(size/2).to_i64())
            let count = rich.cells.cell_len(text)
            let elapsed = std.perf.now_ns()-begin
            if trial > 0 { times.push(elapsed) }
            assert count == size && split.0 == half && split.1 == half
        }
        times.sort()
        let ns = times[10]
        std.sys.Stdio.write_out("1024 groups of $base, median split and measure $ns ns\n")?
    }
    let depths: Vec<u64> = [32,128,512]
    for depth in depths {
        let nested = rich.text.Text.new(std.text.repeat("x",depth*2),"link url")
        for i in 0..depth {
            nested.spans.push(rich.text.Span.new(i.to_i64(),(depth*2-i).to_i64(),"bold"))
        }
        let started = std.perf.now_ns()
        let runs = c.render_spans(nested)
        let elapsed = std.perf.now_ns()-started
        assert runs.len() == depth*2-1
        for i in 0..depth {
            let first = runs[i].resolve_style(c)
            let last = runs[runs.len()-1-i].resolve_style(c)
            assert first.link == "url" && first.link_id() == last.link_id()
            if i > 0 { assert first.link_id() != runs[i-1].resolve_style(c).link_id() }
        }
        std.sys.Stdio.write_out("$depth nested linked spans, render $elapsed ns\n")?
    }
    let sizes: Vec<u64> = [128,512,2048]
    for count in sizes {
        for overlap in [false,true] {
            let text = rich.text.Text.new(std.text.repeat("xＢ",count))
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
                    assert runs[2*i+1].text == "Ｂ" && runs[2*i+1].style == second
                }
            }
            timings.sort()
            let mode = if overlap { "reverse with overlap" } else { "disjoint" }
            std.sys.Stdio.write_out("$count pairs ($mode), median ${timings[4]} ns\n")?
        }
        let code = std.text.repeat("x = 'Ｂ'; ",count)
        let syntax = rich.syntax.Syntax.new(code,"python")
        let syntax_ns: Vec<u64> = []
        let expected_code = "$code\n"
        let length = std.text.char_count(expected_code).to_i64()
        for trial in 0..10 {
            let begin = std.perf.now_ns()
            let highlighted = syntax.highlight(code)
            let elapsed = std.perf.now_ns()-begin
            if trial > 0 { syntax_ns.push(elapsed) }
            assert highlighted.plain == expected_code && highlighted.spans.len() >= count
            for span in highlighted.spans {
                assert span.start >= 0 && span.start < span.end && span.end <= length
            }
        }
        syntax_ns.sort()
        std.sys.Stdio.write_out("$count statements, median highlight ${syntax_ns[4]} ns\n")?
        let dense = rich.text.Text.new(std.text.repeat("xＢ\n",count))
        let cuts: Vec<i64> = []
        for i in 0..count {
            let at = (3*i).to_i64()
            dense.spans.push(rich.text.Span { start: at, end: at+2, style: "bold" })
            cuts.push(at+3)
        }
        let expected = std.text.repeat("[bold]xＢ[/bold]\n",count)
        let markup_ns: Vec<u64> = []
        let divide_ns: Vec<u64> = []
        for trial in 0..10 {
            let started = std.perf.now_ns()
            let markup = dense.markup()
            let divided = std.perf.now_ns()
            let rows = dense.divide(cuts)
            let ended = std.perf.now_ns()
            if trial > 0 {
                markup_ns.push(divided-started)
                divide_ns.push(ended-divided)
            }
            assert markup == expected && rows.len() == count+1
            for i in 0..count {
                assert rows.lines[i].plain == "xＢ\n" && rows.lines[i].spans.len() == 1
                assert rows.lines[i].spans[0].start == 0 && rows.lines[i].spans[0].end == 2
            }
        }
        markup_ns.sort()
        divide_ns.sort()
        std.sys.Stdio.write_out("$count lines, median markup ${markup_ns[4]} ns, divide ${divide_ns[4]} ns\n")?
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
