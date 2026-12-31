"""Build a separate application using the library and compare its stdout to Rich."""

import io
import json
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

root = Path(__file__).resolve().parents[1]
from project import pinned_reference

reference = pinned_reference()
sys.path.insert(0, str(reference))
from rich.align import Align
from rich.columns import Columns
from rich.console import Console
from rich.containers import Lines
from rich.padding import Padding
from rich.panel import Panel
from rich.pretty import Pretty
from rich.progress import Progress
from rich.repr import auto
from rich.style import Style
from rich.styled import Styled
from rich.syntax import Syntax
from rich.table import Table
from rich.text import Text
from rich.theme import Theme
from rich.tree import Tree

output = io.StringIO()
console = Console(file=output, width=28, color_system=None, highlight=False)
console.print("[bold]Welcome[/] :rocket:")
console.print(Panel.fit("Hello, Ｗorld! 🌍"))
heading = Text("Name", "bold")
heading.align("center", 4, "unused")
table = Table(
    heading.plain,
    "Value",
    border_style=Style.parse("blue"),
    row_styles=[Style.parse("bold"), "italic"],
)
table.add_row("answer", "42", style=Style.parse("red"))
console.print(table)
mapping = {"a": 1, "b": 2}
console.print(mapping, end="!")
console.print(mapping, width=12)
console.print("start", mapping, "count", 12, sep="|", end="!")
console.print(Text("left", "bold"), "right", sep=" + ")
console.print("", end="!")
edited = Text("prefix ")
edited.append(Text("body", "red"))
edited.append(" end", "bold")
edited.stylize("italic", 0, 3)
console.print(edited)
active = Style(bold=True, link="url", meta={"event": "open"})
console.print(Text.assemble(("Ａ", active), ("B", Style.null())))
console.print(Text.assemble("start ", edited, ("!", active)))
base = Text("download", style=active)
console.print(base)
console.print(Styled("wrapped", active))
console.print(
    Align.center(Padding("box", (0, 1), style=active, expand=False), style=active)
)
console.print(Padding.indent("signed", -1))
console.print(
    Panel.fit(
        "row",
        title=Text("Results", "red"),
        padding=(0, -1, 0, 1),
        style=active,
        border_style=Style.parse("blue"),
    )
)
branch = Tree("build", style=active, guide_style=Style(bold=True))
branch.add("test", style=Style(italic=True))
console.print(branch)
console.print(Columns([Columns(["a", "b"], padding=(0, -1))]))
console.rule(Text("ready", "italic"), style=active)
console.out("[literal] :rocket:", style=active)
console.print("go", style=active)
console.print(Text.from_markup("[italic]open[/] file", style=active))
console.print(Text.from_ansi("a\nb", style=active))
label = Text.styled("run", active)
label.append(" task", active)
console.print(label)
console.print(Text("  build\n\n    test\n").with_indent_guides(2, style=active))
try:
    edited.append(Text("rejected"), style="")
except ValueError as exc:
    console.print(str(exc))
else:
    raise AssertionError("Rich accepted a second style on Text")
parts = Text("éＡ::cat::")
console.print(parts.split("::", allow_blank=True))
console.print(parts.divide([1, 2]))
console.print(parts.fit(3))
console.print(parts[1:4])
console.print(Pretty([1, 2], expand_all=True, indent_guides=True, indent_size=-2))
console.print(Syntax("\tx\n  y", "text", theme="ansi_dark", tab_size=-2, indent_guides=True))
console.print(Syntax("  ", "text", theme="ansi_dark", tab_size=0, indent_guides=True))
console.print(Text("\tx\n\t\ty", tab_size=4).with_indent_guides(2))
rows = Lines([Text("one"), Text("two"), Text("three")])
rows[1:2] = [Text("middle"), Text("extra")]
console.print(rows[-1])
console.print(Lines(rows[::-2]))
rows[:: -(2**63)] = [Text("last")]
console.print(Lines(rows[:: -(2**63)]))


class Message:
    def __rich__(self):
        return Text("nested conversion")


class Envelope:
    def __rich__(self):
        return Message()


console.print(Panel.fit(Envelope(), padding=0))


@auto
class Bird:
    def __init__(self, name, eats, fly=True):
        self.name = name
        self.eats = eats
        self.fly = fly


@auto(angular=True)
class Aviary:
    def __init__(self, bird):
        self.bird = bird

    def __rich_repr__(self):
        yield self.bird
        yield "label", "green", "green"


penguin = Bird("penguin", ["fish"], False)
gull = Bird("gull", ["fish"])
console.print(gull)
console.print(Aviary(penguin))
console.print(Pretty([gull, penguin], max_length=1, max_string=4))

from rich.prompt import (
    Confirm,
    FloatPrompt,
    IntPrompt,
    InvalidResponse,
    Prompt,
    PromptBase,
)

prompt_checks = []
for kind, choices, default in (
    (PromptBase, ["yes", "no"], "yes"),
    (Prompt, ["yes", "no"], "yes"),
    (IntPrompt, ["123", "456"], 123),
    (FloatPrompt, ["0.25", "0.5"], 0.25),
    (Confirm, ["oui", "non"], True),
):
    name = kind.__name__
    instance = kind("Pick", console=console, choices=choices)
    instance.prompt_suffix = "> "
    instance.pre_prompt()
    question = instance.make_prompt(default)
    answer = instance(default=default, stream=io.StringIO(""))
    instance.on_validate_error("X", InvalidResponse("[red]Invalid[/]"))
    raw = kind.get_input(console, Text("Input> "), False, stream=io.StringIO("a\r\nb"))
    literal = json.dumps(default)
    mark = "?" if kind is Confirm else ""
    selection = json.dumps(choices)
    checked = ""
    if kind is not Confirm:
        selection = f".Some({selection})"
        checked = "?"
    variable = "p" + name
    prompt_checks.extend(
        [
            f'    let {variable} = rich.prompt.{name}.new("Pick",console: console.clone(),choices: {selection})?',
            f'    {variable}.prompt_suffix = "> "',
            f"    {variable}.pre_prompt()",
            f'    assert {variable}.check_choice("{choices[0]}"){checked}',
            f"    assert {variable}.make_prompt(.Some({literal})){mark}.plain == {json.dumps(question.plain)}",
            f"    assert {variable}.render_default({literal}){mark}.plain == {json.dumps(instance.render_default(default).plain)}",
            f'    assert {variable}.__call__(.Some({literal}),.Some(""))? == {json.dumps(answer)}',
            f'    {variable}.on_validate_error("X",rich.prompt.InvalidResponse.new("[red]Invalid[/]"))?',
            f'    assert rich.prompt.{name}.get_input(mut console,rich.text.Text.new("Input> "),false,.Some("a\\r\\nb"))? == {json.dumps(raw)}',
        ]
    )

for name, kind, answer in (("Name", Prompt, "Zoë"), ("Count", IntPrompt, 42)):
    response = kind.ask(name, console=console, stream=io.StringIO(str(answer)))
    if response != answer:
        raise ValueError(f"{name} returned {response!r} instead of {answer!r}")
    prompt_checks.append(
        f'    assert rich.prompt.{kind.__name__}.ask("{name}")? == {json.dumps(answer, ensure_ascii=False)}'
    )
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
    full_theme = Theme({"warning": "red"})
    (workspace / "full.ini").write_text(full_theme.config, encoding="utf-8")
    source_checks = [
        '    let full = rich.theme.Theme.read("full.ini")?',
        f"    assert full.config() == {json.dumps(full_theme.config)}",
    ]
    binary_file = workspace / "reader.data"
    binary_file.write_bytes(b"A\nB\nC\n")
    progress = Progress(disable=True)
    for i, mode in enumerate(("rb", "br", "tr")):
        with progress.open(
            binary_file,
            mode,
            encoding="ignored",
            errors="ignored",
            newline="ignored",
            buffering=3,
        ) as reader:
            source_checks.extend(
                [
                    f'    let file{i} = rich.progress.open("reader.data","{mode}",encoding: "ignored",errors: "ignored",newline: .Some("ignored"),buffering: 3,disable: true)?',
                    f'    assert file{i}.mode == "{reader.mode}"',
                    f"    assert file{i}.read(1)?[0] == {reader.read(1)[0]}",
                    f"    assert file{i}.readline()?.len() == {len(reader.readline())}",
                    f"    assert file{i}.read(2)?[1] == {reader.read(2)[1]}",
                    f"    assert file{i}.seek(0)? == {reader.seek(0)}",
                    f"    assert file{i}.readlines(2)?.len() == {len(reader.readlines(2))}",
                    f"    assert file{i}.tell() == {reader.tell()}",
                    f"    assert file{i}.progress.tasks[0].completed == {float(reader.tell())}",
                    f"    file{i}.close()?",
                ]
            )
    with progress.open(binary_file, "rb", buffering=0) as raw:
        source_checks.extend(
            [
                '    let raw = rich.progress.open("reader.data","rb",buffering: 0,disable: true)?',
                f"    assert raw.readlines(2)?.len() == {len(raw.readlines(2))}",
                f"    assert raw.read(-2)?.len() == {len(raw.read(-2))}",
                "    raw.close()?",
            ]
        )
    with progress.open(binary_file, "rb") as buffered:
        try:
            buffered.read(-2)
        except ValueError:
            source_checks.extend(
                [
                    '    let buffered = rich.progress.open("reader.data","rb",disable: true)?',
                    "    let invalid_size: Option<Vec<u8>> = try buffered.read(-2)",
                    "    assert invalid_size.is_none() && buffered.tell() == 0",
                    "    buffered.close()?",
                ]
            )
        else:
            raise ValueError("Unexpected successful negative read")
    for i, mode in enumerate(("r", "rt")):
        with progress.open(binary_file, mode) as reader:
            source_checks.extend(
                [
                    f'    let text_file{i} = rich.progress.open("reader.data","{mode}",disable: true)?',
                    f"    let relative{i}: Option<u64> = try text_file{i}.seek(1,1)",
                    f"    assert relative{i}.is_none() && text_file{i}.tell() == 0",
                    f"    assert text_file{i}.read_text()? == {json.dumps(reader.read())}",
                    f"    text_file{i}.close()?",
                    f"    assert text_file{i}.closed",
                ]
            )
    for index, encoding in enumerate(
        (
            "utf-8-sig",
            "utf-16",
            "utf-16-le",
            "utf-16-be",
            "utf-32",
            "utf-32-le",
            "utf-32-be",
            "windows-1252",
            "latin-1",
            "ascii",
        )
    ):
        filename = f"example{index}.py"
        source = "# example\r\nimport this\r"
        if encoding.startswith("utf"):
            source += "# café 😀\n"
        elif encoding == "windows-1252":
            source += "# € ‘test’\n"
        elif encoding == "latin-1":
            source += "# café\n"
        path = workspace / filename
        path.write_bytes(source.encode(encoding))
        reference_syntax = Syntax.from_path(str(path), encoding=encoding)
        expected_code = json.dumps(reference_syntax.code, ensure_ascii=False)
        theme_path = workspace / f"theme{index}.ini"
        theme_path.write_bytes("[styles]\r\nnotice = bold red\r".encode(encoding))
        expected_theme = Theme.read(str(theme_path), inherit=False, encoding=encoding)
        expected_style = json.dumps(str(expected_theme.styles["notice"]))
        source_checks.extend(
            [
                f'    let source{index} = rich.syntax.Syntax.from_path("{filename}",encoding: "{encoding}")?',
                f"    assert source{index}.code == {expected_code}",
                f'    let theme{index} = rich.theme.Theme.read("{theme_path.name}",false,"{encoding}")?',
                f'    assert (theme{index}.styles.lookup("notice") ?? rich.style.Style.null()).__str__() == {expected_style}',
                f'    assert source{index}.lexer == "{reference_syntax.lexer.aliases[0]}"',
            ]
        )
    for index, (encoding, data) in enumerate(
        [
            ("ascii", b"abc\xff"),
            ("utf-8", b"\xed\xa0\x80"),
            ("utf-16", b"\xff\xfeA"),
            ("utf-32-be", b"\x00\x11\x00\x00"),
            ("windows-1252", b"\x81"),
        ]
    ):
        invalid_path = workspace / f"invalid{index}.py"
        invalid_path.write_bytes(data)
        try:
            Syntax.from_path(str(invalid_path), encoding=encoding)
        except UnicodeError:
            source_checks.extend(
                [
                    f'    let invalid{index}: Option<rich.syntax.Syntax> = try rich.syntax.Syntax.from_path("{invalid_path.name}",encoding: "{encoding}")',
                    f"    assert invalid{index}.is_none()",
                ]
            )
        else:
            raise ValueError(
                f"Unexpected successful decoding of {data!r} using {encoding}"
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
@derive(rich.repr.Auto)
pub struct Bird { pub name: str, pub eats: Vec<str>, pub fly: bool = true }
@derive(rich.pretty.Represent)
@rich.pretty.Represent(angular: true)
pub struct Aviary { pub bird: Bird }
impl rich.repr.RichReprResult for Aviary {
    fn __rich_repr__(value: Self) -> Vec<rich.repr.Argument> {
        [rich.repr.Argument.new(value.bird),rich.repr.Argument.new("green","label",.Some("green"))]
    }
}
pub fn main() needs { std.sys.Stdio, std.sys.Fs } fails { rich.errors.AssertionError, rich.align.InvalidAlignment, rich.padding.InvalidPadding, rich.rule.InvalidRule, rich.text.ZeroDivisionError, rich.text.EmptySeparator, rich.text.InvalidSlice, rich.text.TextValueError, rich.text.ZeroSliceStep, rich.containers.SliceSizeMismatch, NotFound, std.sys.IoError, rich.errors.UnknownEncoding, rich.errors.StyleSyntaxError, std.Malformed, rich.console.EndOfInput, rich.errors.MarkupError, rich.errors.NotRenderableError, rich.errors.MissingStyle } {
    let console = rich.console.Console.new(width: 28, highlight: false)
    console.print("[bold]Welcome[/] :rocket:")?
    console.print(rich.panel.Panel.fit("Hello, Ｗorld! 🌍"))?
    let fields: Map<str,str> = Map.new()
    fields.insert("event","open")
    let action = rich.style.Style.new(bold: .Some(true),link: "url",meta: .Some(fields))
    let catalog: Map<str,rich.style.Style> = Map.new()
    catalog.insert("action",action.clone())
    let typed = rich.theme.Theme.from_styles(catalog,false)
    let themed = rich.console.Console.new(theme: .Some(typed.clone()))
    assert themed.get_style(action)?.link_id() == action.link_id()
    let named = themed.get_style("action")?
    assert named.link_id() != action.link_id()
    assert named.meta.lookup("event") == .Some("open")
    assert named.bold() == .Some(true)
    let heading = rich.text.Text.new("Name","bold")
    assert (try heading.align("center",4,"unused")).is_ok()
    let column = rich.table.Column.new("",styled_header: .Some(heading),highlight: .Some(true))
    assert column.highlight && (column.styled_header ?? rich.text.Text {}).plain == "Name"
    let table = rich.table.Table.new(["Name","Value"],resolved_border_style: .Some(rich.style.Style.parse("blue")?),resolved_row_styles: [.Some(rich.style.Style.parse("bold")?),.Name("italic")])
    table.add_row(["answer","42"],resolved_style: .Some(rich.style.Style.parse("red")?))
    console.print(table)?
    let mapping: Map<str,i64> = Map.new()
    mapping.insert("a",1)
    mapping.insert("b",2)
    console.print(mapping,end: "!")?
    console.print(mapping,width: 12)?
    console.print(("start",mapping,"count",12i64),sep: "|",end: "!")?
    console.print((rich.text.Text.new("left","bold"),"right"),sep: " + ")?
    console.print("",end: "!")?
    let edited = rich.text.Text.new("prefix ")
    let _ = edited.append(rich.text.Text.new("body","red"))?
    let _ = edited.append(" end","bold")?
    edited.stylize("italic",0,.Some(3))?
    console.print(edited)?
    let pairs: Vec<(str,rich.style.Style)> = [("Ａ",action.clone()),("B",rich.style.Style.null())]
    let typed_text = rich.text.Text.assemble(pairs)?
    assert typed_text.spans.len() == 1
    assert typed_text.spans[0].resolve_style(console).link_id() == action.link_id()
    console.print(typed_text)?
    let mixed: Vec<rich.text.Part> = [.Plain("start "),.Rich(edited.clone()),.Resolved("!",action.clone())]
    console.print(rich.text.Text.assemble(mixed)?)?
    let base = rich.text.Text.new("download","","","",.None,"\\n",std.i64.MAX,[],.Some(action.clone()))
    assert base.spans.is_empty()
    assert base.get_style_at_offset(console,0)?.meta.lookup("event") == .Some("open")
    let base_runs = console.render(base)?
    assert base_runs[0].resolve_style(console).link == "url"
    let styled_rows = console.render_lines(rich.text.Text.new("x"),.Some(console.options().update_width(3)),.Some(action.clone()))?
    assert styled_rows[0][1].resolve_style(console).link_id() == action.link_id()
    assert styled_rows[0][1].resolve_style(console).meta.lookup("event") == .Some("open")
    let clipped = rich.segment.Segment.adjust_line_length([rich.segment.Segment.new("abc")],-1)
    assert clipped[0].text == "ab"
    let applied = rich.segment.Segment.apply_style(clipped,.None,.Some(action.clone()))
    assert applied[0].resolve_style(console).link_id() == action.link_id()
    console.print(base)?
    console.print(rich.styled.Styled.new("wrapped",action))?
    let padded_box = rich.padding.Padding.new("box",[0,1],expand: false,resolved_style: .Some(action.clone()))?
    console.print(rich.align.Align.center(padded_box,resolved_style: .Some(action.clone()))?)?
    console.print(rich.padding.Padding.indent("signed",-1))?
    let framed = rich.panel.Panel.fit("row",styled_title: .Some(rich.text.Text.new("Results","red")),padding: [0,-1,0,1],resolved_style: .Some(action.clone()),resolved_border_style: .Some(rich.style.Style.parse("blue")?))
    console.print(framed)?
    let branch = rich.tree.Tree.new("build",resolved_style: .Some(action.clone()),resolved_guide_style: .Some(rich.style.Style.new(bold: .Some(true))))
    let _ = branch.add("test",resolved_style: .Some(rich.style.Style.new(italic: .Some(true))))
    console.print(branch)?
    let inner_columns = rich.columns.Columns.new(["a","b"],padding: [0,-1])
    console.print(rich.columns.Columns.from_renderables([inner_columns]))?
    console.rule("",styled_title: .Some(rich.text.Text.new("ready","italic")),resolved_style: .Some(action.clone()))?
    console.out("[literal] :rocket:",resolved_style: .Some(action.clone()))?
    console.print("go",resolved_style: .Some(action.clone()))?
    console.print(rich.text.Text.from_markup("[italic]open[/] file","",true,"","","","\\n",.Some(action.clone()))?)?
    console.print(rich.text.Text.from_ansi("a\\nb","","","",.None,"\\n",8,.Some(action.clone())))?
    let label = rich.text.Text.styled("run","","","",.Some(action.clone()))
    let _ = label.append(" task","",.Some(action.clone()))?
    assert label.spans[0].resolve_style(console).link_id() == action.link_id()
    assert label.spans[1].resolve_style(console).meta.lookup("event") == .Some("open")
    console.print(label)?
    let guided = rich.text.Text.new("  build\\n\\n    test\\n").with_indent_guides(.Some(2),"│","",.Some(action.clone()))?
    assert guided.spans[1].resolve_style(console).link_id() == action.link_id()
    console.print(guided)?
    let error = try { let _ = edited.append(rich.text.Text.new("rejected"),"")?; "" } catch {
        rich.text.TextValueError { message } => message.clone(),
    }
    console.print(error)?
    let partitioned = rich.text.Text.new("éＡ::cat::")
    console.print(partitioned.split("::",false,true)?)?
    console.print(partitioned.divide([1,2])?)?
    console.print(partitioned.fit(3)?)?
    console.print(partitioned.__getitem__(rich.text.Slice { start: .Some(1),stop: .Some(4) })?)?
    let integers: Vec<i64> = [1,2]
    console.print(rich.pretty.Pretty.new(integers,expand_all: true,indent_guides: true,indent_size: -2))?
    console.print(rich.syntax.Syntax.new("\\tx\\n  y","text",theme: "ansi_dark",tab_size: -2,indent_guides: true))?
    console.print(rich.syntax.Syntax.new("  ","text",theme: "ansi_dark",tab_size: 0,indent_guides: true))?
    let indented = rich.text.Text.new("\\tx\\n\\t\\ty","","","",.None,"\\n",4)
    console.print(indented.with_indent_guides(.Some(2))?)?
    let rows = rich.containers.Lines.new([rich.text.Text.new("one"),rich.text.Text.new("two"),rich.text.Text.new("three")])
    let replacement: Vec<rich.text.Text> = [rich.text.Text.new("middle"),rich.text.Text.new("extra")]
    let _ = rows.__setitem__(rich.text.Slice { start: .Some(1),stop: .Some(2) },replacement)?
    let last = rows.__getitem__(-1i64)?
    console.print(last)?
    let selected = rows.__getitem__(rich.text.Slice { step: -2 })?
    console.print(rich.containers.Lines.new(selected))?
    let extreme = rich.text.Slice { step: std.i64.MIN }
    let single: Vec<rich.text.Text> = [rich.text.Text.new("last")]
    let _ = rows.__setitem__(extreme,single)?
    let reversed = rows.__getitem__(extreme)?
    console.print(rich.containers.Lines.new(reversed))?
    console.print(rich.panel.Panel.fit(Envelope {},padding: [0]))?
    let penguin = Bird { name: "penguin", eats: ["fish"], fly: false }
    let gull = Bird { name: "gull", eats: ["fish"] }
    console.print(gull)?
    console.print(Aviary { bird: penguin.clone() })?
    let birds: Vec<Bird> = [gull,penguin]
    console.print(rich.pretty.Pretty.new(birds,max_length: .Some(1),max_string: .Some(4)))?
    provide { std.sys.Tty.Live, rich.console.BufferedInput } {
"""
        + "\n".join(source_checks + prompt_checks)
        + """
    }
}
""",
        encoding="utf-8",
        newline="\n",
    )
    subprocess.run(
        ["blood", "build", "app.main", "-o", "./demo"], cwd=workspace, check=True
    )
    actual = subprocess.check_output(
        [workspace / "demo"], cwd=workspace, text=True, input="Zoë\n42\n"
    )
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
