# Parameter defaults

Each Python default is compared with the Blood parameter or its labeled option. Overloads are counted separately. Matching literals have identical types and values after unwrapping an optional value. Expressions and alternative representations such as an empty style string for None need manual review. A required Blood argument can also indicate an overload or a typed context parameter.

- Different literal — 180
- Expression — 88
- Matching literal — 815
- No named parameter — 3
- Required in Blood — 3

| Callable | Parameter | Python | Blood | Review |
|---|---|---|---|---|
| `rich.print_json` | `data` | `None` | `.Null` | `Expression` |
| `rich.inspect` | `title` | `None` | `""` | `Different literal` |
| `rich.align.Align.__init__` | `style` | `None` | `""` | `Different literal` |
| `rich.align.Align.__init__` | `vertical` | `None` | `""` | `Different literal` |
| `rich.align.Align.left` | `style` | `None` | `""` | `Different literal` |
| `rich.align.Align.left` | `vertical` | `None` | `""` | `Different literal` |
| `rich.align.Align.center` | `style` | `None` | `""` | `Different literal` |
| `rich.align.Align.center` | `vertical` | `None` | `""` | `Different literal` |
| `rich.align.Align.right` | `style` | `None` | `""` | `Different literal` |
| `rich.align.Align.right` | `vertical` | `None` | `""` | `Different literal` |
| `rich.align.VerticalCenter.__init__` | `style` | `None` | `""` | `Different literal` |
| `rich.color.Color.get_truecolor` | `theme` | `None` | `rich.terminal_theme.DEFAULT_TERMINAL_THEME()` | `Expression` |
| `rich.columns.Columns.__init__` | `padding` | `(0, 1)` | `[0,1]` | `Different literal` |
| `rich.columns.Columns.__init__` | `renderables` | `None` | `[]` | `Different literal` |
| `rich.columns.Columns.__init__` | `align` | `None` | `"left"` | `Different literal` |
| `rich.columns.Columns.__init__` | `title` | `None` | `""` | `Different literal` |
| `rich.console.ConsoleOptions.__init__` | `overflow` | `None` | `""` | `Different literal` |
| `rich.console.ConsoleOptions.__init__` | `justify` | `None` | `""` | `Different literal` |
| `rich.console.ConsoleOptions.update` | `width` | `NO_CHANGE` | `.None` | `Expression` |
| `rich.console.ConsoleOptions.update` | `min_width` | `NO_CHANGE` | `.None` | `Expression` |
| `rich.console.ConsoleOptions.update` | `max_width` | `NO_CHANGE` | `.None` | `Expression` |
| `rich.console.ConsoleOptions.update` | `justify` | `NO_CHANGE` | `.Unchanged` | `Expression` |
| `rich.console.ConsoleOptions.update` | `overflow` | `NO_CHANGE` | `.Unchanged` | `Expression` |
| `rich.console.ConsoleOptions.update` | `no_wrap` | `NO_CHANGE` | `.Unchanged` | `Expression` |
| `rich.console.ConsoleOptions.update` | `highlight` | `NO_CHANGE` | `.Unchanged` | `Expression` |
| `rich.console.ConsoleOptions.update` | `markup` | `NO_CHANGE` | `.Unchanged` | `Expression` |
| `rich.console.ConsoleOptions.update` | `height` | `NO_CHANGE` | `.None` | `Expression` |
| `rich.console.PagerContext.__init__` | `pager` | `None` | `rich.pager.SystemPager {}` | `Expression` |
| `rich.console.ScreenContext.update` | `style` | `None` | `""` | `Different literal` |
| `rich.console.ConsoleThreadLocals.__init__` | `buffer` | `field(default_factory=list)` | `[]` | `Expression` |
| `rich.console.Console.__init__` | `force_jupyter` | `None` | `false` | `Different literal` |
| `rich.console.Console.__init__` | `width` | `None` | `std.u64.MAX` | `Expression` |
| `rich.console.Console.__init__` | `height` | `None` | `std.u64.MAX` | `Expression` |
| `rich.console.Console.__init__` | `style` | `None` | `""` | `Different literal` |
| `rich.console.Console.__init__` | `emoji_variant` | `None` | `""` | `Different literal` |
| `rich.console.Console.__init__` | `highlighter` | `ReprHighlighter()` | `.None` | `Expression` |
| `rich.console.Console.__init__` | `legacy_windows` | `None` | `false` | `Different literal` |
| `rich.console.Console.__init__` | `_environ` | `None` | `Map.new()` | `Expression` |
| `rich.console.Console.pager` | `pager` | `None` | `rich.pager.SystemPager {}` | `Expression` |
| `rich.console.Console.screen` | `style` | `None` | `""` | `Different literal` |
| `rich.console.Console.render_lines` | `style` | `None` | `""` | `Different literal` |
| `rich.console.Console.render_str` | `justify` | `None` | `""` | `Different literal` |
| `rich.console.Console.render_str` | `overflow` | `None` | `""` | `Different literal` |
| `rich.console.Console.out` | `style` | `None` | `""` | `Different literal` |
| `rich.console.Console.print` | `style` | `None` | `""` | `Different literal` |
| `rich.console.Console.print` | `justify` | `None` | `""` | `Different literal` |
| `rich.console.Console.print` | `overflow` | `None` | `""` | `Different literal` |
| `rich.console.Console.print` | `width` | `None` | `std.u64.MAX` | `Expression` |
| `rich.console.Console.print_json` | `data` | `None` | `.Null` | `Expression` |
| `rich.console.Console.print_exception` | `theme` | `None` | `"ansi_dark"` | `Different literal` |
| `rich.console.Console.print_exception` | `suppress` | `()` | `[]` | `Different literal` |
| `rich.console.Console.log` | `style` | `None` | `""` | `Different literal` |
| `rich.console.Console.log` | `justify` | `None` | `""` | `Different literal` |
| `rich.console.Console.export_html` | `theme` | `None` | `rich.terminal_theme.DEFAULT_TERMINAL_THEME()` | `Expression` |
| `rich.console.Console.export_html` | `code_format` | `None` | `rich._export_format.CONSOLE_HTML_FORMAT` | `Expression` |
| `rich.console.Console.save_html` | `theme` | `None` | `rich.terminal_theme.DEFAULT_TERMINAL_THEME()` | `Expression` |
| `rich.console.Console.save_html` | `code_format` | `CONSOLE_HTML_FORMAT` | `rich._export_format.CONSOLE_HTML_FORMAT` | `Expression` |
| `rich.console.Console.export_svg` | `theme` | `None` | `rich.terminal_theme.SVG_EXPORT_THEME()` | `Expression` |
| `rich.console.Console.export_svg` | `code_format` | `CONSOLE_SVG_FORMAT` | `rich._export_format.CONSOLE_SVG_FORMAT` | `Expression` |
| `rich.console.Console.export_svg` | `unique_id` | `None` | `""` | `Different literal` |
| `rich.console.Console.save_svg` | `theme` | `None` | `rich.terminal_theme.SVG_EXPORT_THEME()` | `Expression` |
| `rich.console.Console.save_svg` | `code_format` | `CONSOLE_SVG_FORMAT` | `rich._export_format.CONSOLE_SVG_FORMAT` | `Expression` |
| `rich.console.Console.save_svg` | `unique_id` | `None` | `""` | `Different literal` |
| `rich.containers.Renderables.__init__` | `renderables` | `None` | `[]` | `Different literal` |
| `rich.containers.Lines.__init__` | `lines` | `()` | `[]` | `Different literal` |
| `rich.control.strip_control_codes` | `_translate_table` | `_CONTROL_STRIP_TRANSLATE` | `STRIP_CONTROL_CODES()` | `Expression` |
| `rich.control.escape_control_codes` | `_translate_table` | `CONTROL_ESCAPE` | `CONTROL_ESCAPE()` | `Expression` |
| `rich.emoji.Emoji.__init__` | `variant` | `None` | `""` | `Different literal` |
| `rich.layout.Layout.__init__` | `renderable` | `None` | `"\x00"` | `Different literal` |
| `rich.layout.Layout.__init__` | `name` | `None` | `""` | `Different literal` |
| `rich.live.Live.__init__` | `renderable` | `None` | `—` | `Required in Blood` |
| `rich.live.Live.__init__` | `console` | `None` | `rich.console.default_console()` | `Expression` |
| `rich.live.Live.__init__` | `refresh_per_second` | `4` | `4.0` | `Different literal` |
| `rich.logging.RichHandler.__init__` | `console` | `None` | `rich.console.default_console()` | `Expression` |
| `rich.logging.RichHandler.__init__` | `level` | `logging.NOTSET` | `0` | `Expression` |
| `rich.logging.RichHandler.__init__` | `tracebacks_theme` | `None` | `"ansi_dark"` | `Different literal` |
| `rich.logging.RichHandler.__init__` | `tracebacks_suppress` | `()` | `[]` | `Different literal` |
| `rich.logging.RichHandler.__init__` | `keywords` | `None` | `["GET","POST","HEAD","PUT","DELETE","OPTIONS","TRACE","PATCH"]` | `Different literal` |
| `rich.markdown.MarkdownContext.__init__` | `inline_code_lexer` | `None` | `""` | `Different literal` |
| `rich.markdown.Markdown.__init__` | `inline_code_theme` | `None` | `""` | `Different literal` |
| `rich.markdown.Markdown.__init__` | `inline_code_lexer` | `None` | `""` | `Different literal` |
| `rich.markdown.Markdown.__init__` | `justify` | `None` | `"left"` | `Different literal` |
| `rich.markup.escape` | `_escape` | `re.compile('(\\\\*)(\\[[a-z#/@][^[]*?])').sub` | `.None` | `Expression` |
| `rich.markup.render` | `emoji_variant` | `None` | `""` | `Different literal` |
| `rich.padding.Padding.__init__` | `pad` | `(0, 0, 0, 0)` | `[0, 0, 0, 0]` | `Different literal` |
| `rich.panel.Panel.__init__` | `box` | `ROUNDED` | `rich.box.ROUNDED()` | `Expression` |
| `rich.panel.Panel.__init__` | `title` | `None` | `""` | `Different literal` |
| `rich.panel.Panel.__init__` | `subtitle` | `None` | `""` | `Different literal` |
| `rich.panel.Panel.__init__` | `padding` | `(0, 1)` | `[0, 1]` | `Different literal` |
| `rich.panel.Panel.fit` | `box` | `ROUNDED` | `rich.box.ROUNDED()` | `Expression` |
| `rich.panel.Panel.fit` | `title` | `None` | `""` | `Different literal` |
| `rich.panel.Panel.fit` | `subtitle` | `None` | `""` | `Different literal` |
| `rich.panel.Panel.fit` | `padding` | `(0, 1)` | `[0, 1]` | `Different literal` |
| `rich.pretty.install` | `console` | `None` | `rich.console.default_console()` | `Expression` |
| `rich.pretty.Pretty.__init__` | `justify` | `None` | `""` | `Different literal` |
| `rich.pretty.Pretty.__init__` | `overflow` | `None` | `""` | `Different literal` |
| `rich.progress.track` | `refresh_per_second` | `10` | `10.0` | `Different literal` |
| `rich.progress.track` | `console` | `None` | `rich.console.default_console()` | `Expression` |
| `rich.progress.track` | `completed` | `0` | `0.0` | `Different literal` |
| `rich.progress.wrap_file` | `console` | `None` | `rich.console.default_console()` | `Expression` |
| `rich.progress.wrap_file` | `refresh_per_second` | `10` | `10.0` | `Different literal` |
| `rich.progress.open` | `errors` | `None` | `""` | `Different literal` |
| `rich.progress.open` | `encoding` | `None` | `""` | `Different literal` |
| `rich.progress.open` | `console` | `None` | `rich.console.default_console()` | `Expression` |
| `rich.progress.open` | `refresh_per_second` | `10` | `10.0` | `Different literal` |
| `rich.progress.open` | `errors` | `None` | `""` | `Different literal` |
| `rich.progress.open` | `encoding` | `None` | `""` | `Different literal` |
| `rich.progress.open` | `console` | `None` | `rich.console.default_console()` | `Expression` |
| `rich.progress.open` | `refresh_per_second` | `10` | `10.0` | `Different literal` |
| `rich.progress.open` | `errors` | `None` | `""` | `Different literal` |
| `rich.progress.open` | `encoding` | `None` | `""` | `Different literal` |
| `rich.progress.open` | `console` | `None` | `rich.console.default_console()` | `Expression` |
| `rich.progress.open` | `refresh_per_second` | `10` | `10.0` | `Different literal` |
| `rich.progress.RenderableColumn.__init__` | `renderable` | `''` | `—` | `Required in Blood` |
| `rich.progress.Task.__init__` | `_lock` | `field(repr=False, default_factory=RLock)` | `—` | `No named parameter` |
| `rich.progress.Task.__init__` | `fields` | `field(default_factory=dict)` | `Map.new()` | `Expression` |
| `rich.progress.Progress.__init__` | `console` | `None` | `rich.console.default_console()` | `Expression` |
| `rich.progress.Progress.__init__` | `refresh_per_second` | `10` | `10.0` | `Different literal` |
| `rich.progress.Progress.track` | `completed` | `0` | `0.0` | `Different literal` |
| `rich.progress.Progress.open` | `errors` | `None` | `""` | `Different literal` |
| `rich.progress.Progress.open` | `encoding` | `None` | `""` | `Different literal` |
| `rich.progress.Progress.open` | `errors` | `None` | `""` | `Different literal` |
| `rich.progress.Progress.open` | `encoding` | `None` | `""` | `Different literal` |
| `rich.progress.Progress.open` | `errors` | `None` | `""` | `Different literal` |
| `rich.progress.Progress.open` | `encoding` | `None` | `""` | `Different literal` |
| `rich.progress.Progress.reset` | `completed` | `0` | `0.0` | `Different literal` |
| `rich.progress.Progress.advance` | `advance` | `1` | `1.0` | `Different literal` |
| `rich.progress.Progress.add_task` | `completed` | `0` | `0.0` | `Different literal` |
| `rich.progress_bar.ProgressBar.__init__` | `completed` | `0` | `0.0` | `Different literal` |
| `rich.prompt.PromptBase.__init__` | `console` | `None` | `rich.console.default_console()` | `Expression` |
| `rich.prompt.PromptBase.__init__` | `choices` | `None` | `[]` | `Different literal` |
| `rich.prompt.PromptBase.ask` | `console` | `None` | `rich.console.default_console()` | `Expression` |
| `rich.prompt.PromptBase.ask` | `choices` | `None` | `[]` | `Different literal` |
| `rich.prompt.PromptBase.ask` | `console` | `None` | `rich.console.default_console()` | `Expression` |
| `rich.prompt.PromptBase.ask` | `choices` | `None` | `[]` | `Different literal` |
| `rich.prompt.PromptBase.ask` | `console` | `None` | `rich.console.default_console()` | `Expression` |
| `rich.prompt.PromptBase.ask` | `choices` | `None` | `[]` | `Different literal` |
| `rich.prompt.PromptBase.ask` | `default` | `...` | `.None` | `Different literal` |
| `rich.prompt.PromptBase.__call__` | `default` | `...` | `.None` | `Different literal` |
| `rich.prompt.Confirm.__call__` | `default` | `...` | `.None` | `Different literal` |
| `rich.prompt.Confirm.__init__` | `console` | `None` | `rich.console.default_console()` | `Expression` |
| `rich.prompt.Confirm.__init__` | `choices` | `None` | `["y","n"]` | `Different literal` |
| `rich.prompt.Confirm.ask` | `console` | `None` | `rich.console.default_console()` | `Expression` |
| `rich.prompt.Confirm.ask` | `choices` | `None` | `["y","n"]` | `Different literal` |
| `rich.prompt.Confirm.ask` | `console` | `None` | `rich.console.default_console()` | `Expression` |
| `rich.prompt.Confirm.ask` | `choices` | `None` | `["y","n"]` | `Different literal` |
| `rich.prompt.Confirm.ask` | `console` | `None` | `rich.console.default_console()` | `Expression` |
| `rich.prompt.Confirm.ask` | `choices` | `None` | `["y","n"]` | `Different literal` |
| `rich.prompt.Confirm.ask` | `default` | `...` | `.None` | `Different literal` |
| `rich.prompt.FloatPrompt.__call__` | `default` | `...` | `.None` | `Different literal` |
| `rich.prompt.FloatPrompt.__init__` | `console` | `None` | `rich.console.default_console()` | `Expression` |
| `rich.prompt.FloatPrompt.__init__` | `choices` | `None` | `[]` | `Different literal` |
| `rich.prompt.FloatPrompt.ask` | `console` | `None` | `rich.console.default_console()` | `Expression` |
| `rich.prompt.FloatPrompt.ask` | `choices` | `None` | `[]` | `Different literal` |
| `rich.prompt.FloatPrompt.ask` | `console` | `None` | `rich.console.default_console()` | `Expression` |
| `rich.prompt.FloatPrompt.ask` | `choices` | `None` | `[]` | `Different literal` |
| `rich.prompt.FloatPrompt.ask` | `console` | `None` | `rich.console.default_console()` | `Expression` |
| `rich.prompt.FloatPrompt.ask` | `choices` | `None` | `[]` | `Different literal` |
| `rich.prompt.FloatPrompt.ask` | `default` | `...` | `.None` | `Different literal` |
| `rich.prompt.IntPrompt.__call__` | `default` | `...` | `.None` | `Different literal` |
| `rich.prompt.IntPrompt.__init__` | `console` | `None` | `rich.console.default_console()` | `Expression` |
| `rich.prompt.IntPrompt.__init__` | `choices` | `None` | `[]` | `Different literal` |
| `rich.prompt.IntPrompt.ask` | `console` | `None` | `rich.console.default_console()` | `Expression` |
| `rich.prompt.IntPrompt.ask` | `choices` | `None` | `[]` | `Different literal` |
| `rich.prompt.IntPrompt.ask` | `console` | `None` | `rich.console.default_console()` | `Expression` |
| `rich.prompt.IntPrompt.ask` | `choices` | `None` | `[]` | `Different literal` |
| `rich.prompt.IntPrompt.ask` | `console` | `None` | `rich.console.default_console()` | `Expression` |
| `rich.prompt.IntPrompt.ask` | `choices` | `None` | `[]` | `Different literal` |
| `rich.prompt.IntPrompt.ask` | `default` | `...` | `.None` | `Different literal` |
| `rich.prompt.Prompt.__call__` | `default` | `...` | `.None` | `Different literal` |
| `rich.prompt.Prompt.__init__` | `console` | `None` | `rich.console.default_console()` | `Expression` |
| `rich.prompt.Prompt.__init__` | `choices` | `None` | `[]` | `Different literal` |
| `rich.prompt.Prompt.ask` | `console` | `None` | `rich.console.default_console()` | `Expression` |
| `rich.prompt.Prompt.ask` | `choices` | `None` | `[]` | `Different literal` |
| `rich.prompt.Prompt.ask` | `console` | `None` | `rich.console.default_console()` | `Expression` |
| `rich.prompt.Prompt.ask` | `choices` | `None` | `[]` | `Different literal` |
| `rich.prompt.Prompt.ask` | `console` | `None` | `rich.console.default_console()` | `Expression` |
| `rich.prompt.Prompt.ask` | `choices` | `None` | `[]` | `Different literal` |
| `rich.prompt.Prompt.ask` | `default` | `...` | `.None` | `Different literal` |
| `rich.repr.auto` | `cls` | `None` | `—` | `No named parameter` |
| `rich.repr.auto` | `angular` | `None` | `false` | `Different literal` |
| `rich.repr.rich_repr` | `cls` | `None` | `—` | `No named parameter` |
| `rich.scope.render_scope` | `title` | `None` | `""` | `Different literal` |
| `rich.scope.render_scope` | `overflow` | `None` | `""` | `Different literal` |
| `rich.screen.Screen.__init__` | `style` | `None` | `""` | `Different literal` |
| `rich.segment.Segment.apply_style` | `post_style` | `None` | `""` | `Different literal` |
| `rich.segment.Segment.apply_style` | `style` | `None` | `""` | `Different literal` |
| `rich.segment.Segment.split_and_crop_lines` | `style` | `None` | `""` | `Different literal` |
| `rich.segment.Segment.adjust_line_length` | `style` | `None` | `""` | `Different literal` |
| `rich.segment.Segment.set_shape` | `style` | `None` | `""` | `Different literal` |
| `rich.spinner.Spinner.__init__` | `style` | `None` | `""` | `Different literal` |
| `rich.spinner.Spinner.update` | `style` | `None` | `""` | `Different literal` |
| `rich.status.Status.__init__` | `console` | `None` | `rich.console.default_console()` | `Expression` |
| `rich.style.Style.__init__` | `link` | `None` | `""` | `Different literal` |
| `rich.style.Style.__init__` | `meta` | `None` | `Map.new()` | `Expression` |
| `rich.style.Style.on` | `meta` | `None` | `Map.new()` | `Expression` |
| `rich.style.Style.get_html_style` | `theme` | `None` | `rich.terminal_theme.DEFAULT_TERMINAL_THEME()` | `Expression` |
| `rich.style.Style.update_link` | `link` | `None` | `""` | `Different literal` |
| `rich.style.Style.render` | `color_system` | `ColorSystem.TRUECOLOR` | `"truecolor"` | `Expression` |
| `rich.syntax.Syntax.__init__` | `theme` | `DEFAULT_THEME` | `"monokai"` | `Expression` |
| `rich.syntax.Syntax.__init__` | `highlight_lines` | `None` | `[]` | `Different literal` |
| `rich.syntax.Syntax.__init__` | `background_color` | `None` | `""` | `Different literal` |
| `rich.syntax.Syntax.__init__` | `padding` | `0` | `[0]` | `Different literal` |
| `rich.syntax.Syntax.from_path` | `padding` | `0` | `[0]` | `Different literal` |
| `rich.syntax.Syntax.from_path` | `background_color` | `None` | `""` | `Different literal` |
| `rich.syntax.Syntax.from_path` | `highlight_lines` | `None` | `[]` | `Different literal` |
| `rich.syntax.Syntax.from_path` | `theme` | `DEFAULT_THEME` | `"monokai"` | `Expression` |
| `rich.syntax.Syntax.from_path` | `lexer` | `None` | `""` | `Different literal` |
| `rich.syntax.Syntax.guess_lexer` | `code` | `None` | `""` | `Different literal` |
| `rich.table.Column.__init__` | `_cells` | `field(default_factory=list)` | `[]` | `Expression` |
| `rich.table.Row.__init__` | `style` | `None` | `""` | `Different literal` |
| `rich.table.Table.__init__` | `title` | `None` | `""` | `Different literal` |
| `rich.table.Table.__init__` | `caption` | `None` | `""` | `Different literal` |
| `rich.table.Table.__init__` | `box` | `box.HEAVY_HEAD` | `.Some(rich.box.HEAVY_HEAD())` | `Expression` |
| `rich.table.Table.__init__` | `padding` | `(0, 1)` | `[0,1]` | `Different literal` |
| `rich.table.Table.__init__` | `row_styles` | `None` | `[]` | `Different literal` |
| `rich.table.Table.__init__` | `border_style` | `None` | `""` | `Different literal` |
| `rich.table.Table.__init__` | `title_style` | `None` | `"table.title"` | `Different literal` |
| `rich.table.Table.__init__` | `caption_style` | `None` | `"table.caption"` | `Different literal` |
| `rich.table.Table.grid` | `padding` | `0` | `[0]` | `Different literal` |
| `rich.table.Table.add_column` | `header_style` | `None` | `""` | `Different literal` |
| `rich.table.Table.add_column` | `footer_style` | `None` | `""` | `Different literal` |
| `rich.table.Table.add_column` | `style` | `None` | `""` | `Different literal` |
| `rich.table.Table.add_row` | `style` | `None` | `""` | `Different literal` |
| `rich.text.Text.__init__` | `justify` | `None` | `""` | `Different literal` |
| `rich.text.Text.__init__` | `overflow` | `None` | `""` | `Different literal` |
| `rich.text.Text.__init__` | `tab_size` | `None` | `0` | `Different literal` |
| `rich.text.Text.__init__` | `spans` | `None` | `[]` | `Different literal` |
| `rich.text.Text.from_markup` | `emoji_variant` | `None` | `""` | `Different literal` |
| `rich.text.Text.from_markup` | `justify` | `None` | `""` | `Different literal` |
| `rich.text.Text.from_markup` | `overflow` | `None` | `""` | `Different literal` |
| `rich.text.Text.from_ansi` | `justify` | `None` | `""` | `Different literal` |
| `rich.text.Text.from_ansi` | `overflow` | `None` | `""` | `Different literal` |
| `rich.text.Text.styled` | `justify` | `None` | `""` | `Different literal` |
| `rich.text.Text.styled` | `overflow` | `None` | `""` | `Different literal` |
| `rich.text.Text.assemble` | `justify` | `None` | `""` | `Different literal` |
| `rich.text.Text.assemble` | `overflow` | `None` | `""` | `Different literal` |
| `rich.text.Text.assemble` | `meta` | `None` | `Map.new()` | `Expression` |
| `rich.text.Text.on` | `meta` | `None` | `Map.new()` | `Expression` |
| `rich.text.Text.highlight_regex` | `style` | `None` | `""` | `Different literal` |
| `rich.text.Text.expand_tabs` | `tab_size` | `None` | `0` | `Different literal` |
| `rich.text.Text.truncate` | `overflow` | `None` | `""` | `Different literal` |
| `rich.text.Text.append` | `style` | `None` | `""` | `Different literal` |
| `rich.text.Text.wrap` | `justify` | `None` | `""` | `Different literal` |
| `rich.text.Text.wrap` | `overflow` | `None` | `""` | `Different literal` |
| `rich.theme.Theme.__init__` | `styles` | `None` | `Map.new()` | `Expression` |
| `rich.theme.Theme.from_file` | `source` | `None` | `""` | `Different literal` |
| `rich.theme.Theme.read` | `encoding` | `None` | `"utf-8"` | `Different literal` |
| `rich.traceback.install` | `console` | `None` | `rich.console.default_console()` | `Expression` |
| `rich.traceback.install` | `theme` | `None` | `"ansi_dark"` | `Different literal` |
| `rich.traceback.install` | `locals_max_length` | `LOCALS_MAX_LENGTH` | `10` | `Expression` |
| `rich.traceback.install` | `locals_max_string` | `LOCALS_MAX_STRING` | `80` | `Expression` |
| `rich.traceback.install` | `locals_hide_sunder` | `None` | `false` | `Different literal` |
| `rich.traceback.install` | `locals_overflow` | `None` | `""` | `Different literal` |
| `rich.traceback.install` | `suppress` | `()` | `[]` | `Different literal` |
| `rich.traceback.Stack.__init__` | `exceptions` | `field(default_factory=list)` | `[]` | `Expression` |
| `rich.traceback.Stack.__init__` | `notes` | `field(default_factory=list)` | `[]` | `Expression` |
| `rich.traceback.Stack.__init__` | `frames` | `field(default_factory=list)` | `[]` | `Expression` |
| `rich.traceback.Traceback.__init__` | `trace` | `None` | `—` | `Required in Blood` |
| `rich.traceback.Traceback.__init__` | `theme` | `None` | `"ansi_dark"` | `Different literal` |
| `rich.traceback.Traceback.__init__` | `locals_max_length` | `LOCALS_MAX_LENGTH` | `10` | `Expression` |
| `rich.traceback.Traceback.__init__` | `locals_max_string` | `LOCALS_MAX_STRING` | `80` | `Expression` |
| `rich.traceback.Traceback.__init__` | `locals_overlow` | `None` | `"fold"` | `Different literal` |
| `rich.traceback.Traceback.__init__` | `suppress` | `()` | `[]` | `Different literal` |
| `rich.traceback.Traceback.from_exception` | `theme` | `None` | `"ansi_dark"` | `Different literal` |
| `rich.traceback.Traceback.from_exception` | `locals_max_length` | `LOCALS_MAX_LENGTH` | `10` | `Expression` |
| `rich.traceback.Traceback.from_exception` | `locals_max_string` | `LOCALS_MAX_STRING` | `80` | `Expression` |
| `rich.traceback.Traceback.from_exception` | `locals_overflow` | `None` | `"fold"` | `Different literal` |
| `rich.traceback.Traceback.from_exception` | `suppress` | `()` | `[]` | `Different literal` |
| `rich.traceback.Traceback.extract` | `locals_max_length` | `LOCALS_MAX_LENGTH` | `10` | `Expression` |
| `rich.traceback.Traceback.extract` | `locals_max_string` | `LOCALS_MAX_STRING` | `80` | `Expression` |
| `rich.traceback.Traceback.extract` | `_visited_exceptions` | `None` | `[]` | `Different literal` |
| `rich.tree.Tree.add` | `style` | `None` | `""` | `Different literal` |
| `rich.tree.Tree.add` | `guide_style` | `None` | `""` | `Different literal` |
