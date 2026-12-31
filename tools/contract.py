"""Enforce the reviewed Blood mappings independently of the generated reports."""

# Alias and type-variable declarations are represented by concrete parameter
# types, traits or generic constraints at use sites. See docs/COMPATIBILITY.md.
TYPE_NAMES = {
    "rich.console.HighlighterType",
    "rich.console.RenderableType",
    "rich.console.RenderResult",
    "rich.containers.T",
    "rich.progress.ProgressType",
    "rich.progress.GetTimeCallable",
    "rich.prompt.PromptType",
    "rich.prompt.DefaultType",
    "rich.repr.T",
    "rich.repr.Result",
    "rich.style.StyleType",
    "rich.syntax.TokenType",
    "rich.syntax.SyntaxPosition",
    "rich.text.TextType",
    "rich.text.GetStyleCallable",
    "rich.tree.GuideType",
}
COPY_METHODS = {
    "rich.console.ConsoleOptions.copy": "clone",
    "rich.text.Text.copy": "duplicate",
    "rich.style.Style.copy": "duplicate",
    "rich.table.Column.copy": "duplicate",
}


# The compiler supplies clone. Check the handwritten replacements by name.
def check_names(missing, declared, inherited_missing):
    errors = sorted(missing - TYPE_NAMES - COPY_METHODS.keys())
    for source, target in COPY_METHODS.items():
        replacement = source.rsplit(".", 1)[0] + "." + target
        if source in missing and target != "clone" and replacement not in declared:
            errors.append(replacement)
    if errors or inherited_missing:
        raise SystemExit(
            f"Unmapped public names {errors}, inherited gaps {inherited_missing}"
        )


# Python descriptors, decorators and frame introspection supply these implicitly.
OMITTED = {
    "rich.reconfigure": {"args", "kwargs"},
    "rich.repr.auto": {"cls"},
    "rich.repr.rich_repr": {"cls"},
    "rich.syntax.PaddingProperty.__get__": {"objtype"},
    # Task mutations require exclusive access in Blood. There is no Python RLock.
    "rich.progress.Task.__init__": {"_lock"},
}
REQUIRED = {
    ("rich.live.Live.__init__", "renderable"),
    ("rich.progress.RenderableColumn.__init__", "renderable"),
    ("rich.traceback.Traceback.__init__", "trace"),
}
EXTRA = {
    "rich.markdown.Markdown.__init__": {"resolved_style"},
    "rich.emoji.Emoji.__init__": {"resolved_style"},
    "rich.spinner.Spinner.__init__": {"resolved_style"},
    "rich.spinner.Spinner.update": {"resolved_style"},
    "rich.status.Status.__init__": {"resolved_spinner_style"},
    "rich.status.Status.update": {"resolved_spinner_style"},
    "rich.console.Console.status": {"resolved_spinner_style"},
    "rich.progress.SpinnerColumn.__init__": {"resolved_style", "styled_finished_text"},
    "rich.progress.SpinnerColumn.set_spinner": {"resolved_spinner_style"},
    "rich.progress.open": {
        "resolved_style",
        "resolved_complete_style",
        "resolved_finished_style",
        "resolved_pulse_style",
    },
    "rich.progress.track": {
        "resolved_style",
        "resolved_complete_style",
        "resolved_finished_style",
        "resolved_pulse_style",
    },
    "rich.progress.wrap_file": {
        "resolved_style",
        "resolved_complete_style",
        "resolved_finished_style",
        "resolved_pulse_style",
    },
    "rich.progress.TextColumn.__init__": {"resolved_style"},
    "rich.progress.TaskProgressColumn.__init__": {"resolved_style"},
    "rich.progress_bar.ProgressBar.__init__": {
        "resolved_style",
        "resolved_complete_style",
        "resolved_finished_style",
        "resolved_pulse_style",
    },
    "rich.progress.BarColumn.__init__": {
        "resolved_style",
        "resolved_complete_style",
        "resolved_finished_style",
        "resolved_pulse_style",
    },
    "rich.bar.Bar.__init__": {"resolved_color", "resolved_bgcolor"},
    "rich.align.Align.__init__": {"resolved_style"},
    "rich.align.Align.left": {"resolved_style"},
    "rich.align.Align.center": {"resolved_style"},
    "rich.align.Align.right": {"resolved_style"},
    "rich.align.VerticalCenter.__init__": {"resolved_style"},
    "rich.padding.Padding.__init__": {"resolved_style"},
    "rich.columns.Columns.__init__": {"styled_title"},
    "rich.console.Console.__init__": {"resolved_style"},
    "rich.console.Console.out": {"resolved_style"},
    "rich.console.Console.print": {"resolved_style"},
    "rich.rule.Rule.__init__": {"styled_title", "resolved_style"},
    "rich.console.Console.rule": {"styled_title", "resolved_style"},
    "rich.console.Console.render_str": {"resolved_style"},
    "rich.markup.render": {"resolved_style"},
    "rich.text.Text.__init__": {"resolved_style"},
    "rich.text.Text.from_markup": {"resolved_style"},
    "rich.text.Text.from_ansi": {"resolved_style"},
    "rich.text.Text.assemble": {"resolved_style"},
    "rich.text.Text.append": {"resolved_style"},
    "rich.text.Text.styled": {"resolved_style"},
    "rich.text.Text.with_indent_guides": {"resolved_style"},
    "rich.inspect": {"attributes", "method_names", "doc"},
    "rich.console.group": {"renderables"},
    "rich.console.Console.print_exception": {"traceback"},
    "rich.console.Console.log": {"frames"},
    "rich.live_render.LiveRender.__init__": {"resolved_style"},
    "rich.screen.Screen.__init__": {"resolved_style"},
    "rich.tree.Tree.__init__": {"resolved_style", "resolved_guide_style"},
    "rich.tree.Tree.add": {"resolved_style", "resolved_guide_style"},
    "rich.panel.Panel.__init__": {
        "styled_title",
        "styled_subtitle",
        "resolved_style",
        "resolved_border_style",
    },
    "rich.panel.Panel.fit": {
        "styled_title",
        "styled_subtitle",
        "resolved_style",
        "resolved_border_style",
    },
    "rich.repr.auto": {"name", "object", "angular"},
    "rich.repr.rich_repr": {"name", "args", "angular"},
    "rich.table.Table.__init__": {
        "styled_title",
        "styled_caption",
        "resolved_style",
        "resolved_row_styles",
        "resolved_header_style",
        "resolved_footer_style",
        "resolved_border_style",
        "resolved_title_style",
        "resolved_caption_style",
    },
    "rich.table.Row.__init__": {"resolved_style"},
    "rich.table.Table.add_row": {"resolved_style"},
    **{
        name: {
            "styled_header",
            "styled_footer",
            "resolved_style",
            "resolved_header_style",
            "resolved_footer_style",
        }
        for name in ("rich.table.Column.__init__", "rich.table.Table.add_column")
    },
    **{
        f"rich.prompt.{kind}.{method}": {"default"}
        for kind in ("PromptBase", "Prompt", "Confirm", "IntPrompt", "FloatPrompt")
        for method in ("ask", "__call__")
    },
}


def check_parameters(name, expected, actual, status, console_settings):
    if status == "Field access" or (status == "No function" and name in COPY_METHODS):
        return
    if name == "rich.reconfigure":
        if actual != console_settings:
            raise SystemExit("reconfigure must expose the complete console settings")
        return
    allowed = EXTRA.get(name, set())
    shared = [key for key in expected if key in actual]
    ordered = [key for key in actual if key in expected]
    if (
        status == "No function"
        or set(expected) - set(actual) - OMITTED.get(name, set())
        or set(actual) - set(expected) - allowed
        or shared != ordered
    ):
        raise SystemExit(f"Unreviewed signature for {name}: {expected} -> {actual}")


def check_default(name, key, status):
    if status == "No named parameter" and key not in OMITTED.get(name, set()):
        raise SystemExit(f"Missing default parameter {name}.{key}")
    if status == "Required in Blood" and (name, key) not in REQUIRED:
        raise SystemExit(f"Optional parameter became required: {name}.{key}")
