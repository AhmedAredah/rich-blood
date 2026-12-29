# Parameter defaults

Each Python default is compared with the Blood parameter or its labeled option. Overloads are counted separately. Matching literals have identical types and values after unwrapping an optional value. Expressions and alternative representations such as an empty style string for None need manual review. A required Blood argument can also indicate an overload or a typed context parameter.

- Different literal — 138
- Expression — 45
- Matching literal — 496
- No named parameter — 176
- Required in Blood — 25

| Callable | Parameter | Python | Blood | Review |
|---|---|---|---|---|
| `rich.print_json` | `json` | `None` | `""` | `Different literal` |
| `rich.print_json` | `data` | `None` | `.Null` | `Expression` |
| `rich.print_json` | `skip_keys` | `False` | `—` | `No named parameter` |
| `rich.print_json` | `check_circular` | `True` | `—` | `No named parameter` |
| `rich.print_json` | `allow_nan` | `True` | `—` | `No named parameter` |
| `rich.print_json` | `default` | `None` | `—` | `No named parameter` |
| `rich.inspect` | `title` | `None` | `""` | `Different literal` |
| `rich.align.Align.__init__` | `style` | `None` | `""` | `Different literal` |
| `rich.align.Align.__init__` | `vertical` | `None` | `""` | `Different literal` |
| `rich.align.Align.left` | `style` | `None` | `""` | `Different literal` |
| `rich.align.Align.left` | `vertical` | `None` | `"top"` | `Different literal` |
| `rich.align.Align.center` | `style` | `None` | `""` | `Different literal` |
| `rich.align.Align.center` | `vertical` | `None` | `"top"` | `Different literal` |
| `rich.align.Align.right` | `style` | `None` | `""` | `Different literal` |
| `rich.align.Align.right` | `vertical` | `None` | `"top"` | `Different literal` |
| `rich.align.VerticalCenter.__init__` | `style` | `None` | `""` | `Different literal` |
| `rich.color.Color.get_truecolor` | `theme` | `None` | `—` | `Required in Blood` |
| `rich.columns.Columns.__init__` | `padding` | `(0, 1)` | `[0,1]` | `Different literal` |
| `rich.columns.Columns.__init__` | `renderables` | `None` | `[]` | `Different literal` |
| `rich.columns.Columns.__init__` | `align` | `None` | `"left"` | `Different literal` |
| `rich.columns.Columns.__init__` | `title` | `None` | `""` | `Different literal` |
| `rich.console.ConsoleOptions.update` | `width` | `NO_CHANGE` | `.None` | `Expression` |
| `rich.console.ConsoleOptions.update` | `min_width` | `NO_CHANGE` | `.None` | `Expression` |
| `rich.console.ConsoleOptions.update` | `max_width` | `NO_CHANGE` | `.None` | `Expression` |
| `rich.console.ConsoleOptions.update` | `justify` | `NO_CHANGE` | `.None` | `Expression` |
| `rich.console.ConsoleOptions.update` | `overflow` | `NO_CHANGE` | `.None` | `Expression` |
| `rich.console.ConsoleOptions.update` | `no_wrap` | `NO_CHANGE` | `.None` | `Expression` |
| `rich.console.ConsoleOptions.update` | `highlight` | `NO_CHANGE` | `.None` | `Expression` |
| `rich.console.ConsoleOptions.update` | `markup` | `NO_CHANGE` | `.None` | `Expression` |
| `rich.console.ConsoleOptions.update` | `height` | `NO_CHANGE` | `.None` | `Expression` |
| `rich.console.PagerContext.__init__` | `pager` | `None` | `—` | `Required in Blood` |
| `rich.console.ScreenContext.update` | `style` | `None` | `""` | `Different literal` |
| `rich.console.Console.__init__` | `force_terminal` | `None` | `false` | `Different literal` |
| `rich.console.Console.__init__` | `force_jupyter` | `None` | `false` | `Different literal` |
| `rich.console.Console.__init__` | `width` | `None` | `0` | `Different literal` |
| `rich.console.Console.__init__` | `height` | `None` | `0` | `Different literal` |
| `rich.console.Console.__init__` | `style` | `None` | `""` | `Different literal` |
| `rich.console.Console.__init__` | `no_color` | `None` | `false` | `Different literal` |
| `rich.console.Console.__init__` | `emoji_variant` | `None` | `""` | `Different literal` |
| `rich.console.Console.__init__` | `highlighter` | `ReprHighlighter()` | `.None` | `Expression` |
| `rich.console.Console.__init__` | `legacy_windows` | `None` | `false` | `Different literal` |
| `rich.console.Console.__init__` | `_environ` | `None` | `Map.new()` | `Expression` |
| `rich.console.Console.pager` | `pager` | `None` | `—` | `Required in Blood` |
| `rich.console.Console.screen` | `style` | `None` | `""` | `Different literal` |
| `rich.console.Console.render_lines` | `options` | `None` | `—` | `Required in Blood` |
| `rich.console.Console.render_lines` | `style` | `None` | `""` | `Different literal` |
| `rich.console.Console.render_str` | `justify` | `None` | `""` | `Different literal` |
| `rich.console.Console.render_str` | `overflow` | `None` | `""` | `Different literal` |
| `rich.console.Console.out` | `style` | `None` | `""` | `Different literal` |
| `rich.console.Console.print` | `style` | `None` | `""` | `Different literal` |
| `rich.console.Console.print` | `justify` | `None` | `""` | `Different literal` |
| `rich.console.Console.print` | `overflow` | `None` | `""` | `Different literal` |
| `rich.console.Console.print` | `width` | `None` | `0` | `Different literal` |
| `rich.console.Console.print_json` | `json` | `None` | `""` | `Different literal` |
| `rich.console.Console.print_json` | `data` | `None` | `.Null` | `Expression` |
| `rich.console.Console.print_json` | `skip_keys` | `False` | `—` | `No named parameter` |
| `rich.console.Console.print_json` | `check_circular` | `True` | `—` | `No named parameter` |
| `rich.console.Console.print_json` | `allow_nan` | `True` | `—` | `No named parameter` |
| `rich.console.Console.print_json` | `default` | `None` | `—` | `No named parameter` |
| `rich.console.Console.update_screen` | `region` | `None` | `—` | `Required in Blood` |
| `rich.console.Console.update_screen` | `options` | `None` | `—` | `No named parameter` |
| `rich.console.Console.print_exception` | `width` | `100` | `—` | `No named parameter` |
| `rich.console.Console.print_exception` | `extra_lines` | `3` | `—` | `No named parameter` |
| `rich.console.Console.print_exception` | `theme` | `None` | `—` | `No named parameter` |
| `rich.console.Console.print_exception` | `word_wrap` | `False` | `—` | `No named parameter` |
| `rich.console.Console.print_exception` | `show_locals` | `False` | `—` | `No named parameter` |
| `rich.console.Console.print_exception` | `suppress` | `()` | `—` | `No named parameter` |
| `rich.console.Console.print_exception` | `max_frames` | `100` | `—` | `No named parameter` |
| `rich.console.Console.log` | `sep` | `' '` | `—` | `No named parameter` |
| `rich.console.Console.log` | `end` | `'\n'` | `—` | `No named parameter` |
| `rich.console.Console.log` | `style` | `None` | `—` | `No named parameter` |
| `rich.console.Console.log` | `justify` | `None` | `—` | `No named parameter` |
| `rich.console.Console.log` | `emoji` | `None` | `—` | `No named parameter` |
| `rich.console.Console.log` | `markup` | `None` | `—` | `No named parameter` |
| `rich.console.Console.log` | `highlight` | `None` | `—` | `No named parameter` |
| `rich.console.Console.log` | `log_locals` | `False` | `—` | `No named parameter` |
| `rich.console.Console.log` | `_stack_offset` | `1` | `—` | `No named parameter` |
| `rich.console.Console.input` | `prompt` | `''` | `—` | `Required in Blood` |
| `rich.console.Console.input` | `markup` | `True` | `—` | `No named parameter` |
| `rich.console.Console.input` | `emoji` | `True` | `—` | `No named parameter` |
| `rich.console.Console.input` | `password` | `False` | `—` | `No named parameter` |
| `rich.console.Console.input` | `stream` | `None` | `—` | `No named parameter` |
| `rich.console.Console.export_html` | `theme` | `None` | `rich.terminal_theme.DEFAULT_TERMINAL_THEME()` | `Expression` |
| `rich.console.Console.export_html` | `code_format` | `None` | `""` | `Different literal` |
| `rich.console.Console.save_html` | `theme` | `None` | `rich.terminal_theme.DEFAULT_TERMINAL_THEME()` | `Expression` |
| `rich.console.Console.save_html` | `code_format` | `CONSOLE_HTML_FORMAT` | `""` | `Expression` |
| `rich.console.Console.export_svg` | `theme` | `None` | `rich.terminal_theme.SVG_EXPORT_THEME()` | `Expression` |
| `rich.console.Console.export_svg` | `code_format` | `CONSOLE_SVG_FORMAT` | `rich._export_format.CONSOLE_SVG_FORMAT` | `Expression` |
| `rich.console.Console.export_svg` | `unique_id` | `None` | `""` | `Different literal` |
| `rich.console.Console.save_svg` | `theme` | `None` | `rich.terminal_theme.SVG_EXPORT_THEME()` | `Expression` |
| `rich.console.Console.save_svg` | `code_format` | `CONSOLE_SVG_FORMAT` | `rich._export_format.CONSOLE_SVG_FORMAT` | `Expression` |
| `rich.console.Console.save_svg` | `unique_id` | `None` | `""` | `Different literal` |
| `rich.containers.Renderables.__init__` | `renderables` | `None` | `—` | `Required in Blood` |
| `rich.containers.Lines.__init__` | `lines` | `()` | `[]` | `Different literal` |
| `rich.control.strip_control_codes` | `_translate_table` | `_CONTROL_STRIP_TRANSLATE` | `STRIP_CONTROL_CODES()` | `Expression` |
| `rich.control.escape_control_codes` | `_translate_table` | `CONTROL_ESCAPE` | `CONTROL_ESCAPE()` | `Expression` |
| `rich.emoji.Emoji.__init__` | `variant` | `None` | `""` | `Different literal` |
| `rich.json.JSON.__init__` | `default` | `None` | `—` | `No named parameter` |
| `rich.json.JSON.__init__` | `allow_nan` | `True` | `—` | `No named parameter` |
| `rich.json.JSON.__init__` | `check_circular` | `True` | `—` | `No named parameter` |
| `rich.json.JSON.__init__` | `skip_keys` | `False` | `—` | `No named parameter` |
| `rich.json.JSON.from_data` | `default` | `None` | `—` | `No named parameter` |
| `rich.json.JSON.from_data` | `allow_nan` | `True` | `—` | `No named parameter` |
| `rich.json.JSON.from_data` | `check_circular` | `True` | `—` | `No named parameter` |
| `rich.json.JSON.from_data` | `skip_keys` | `False` | `—` | `No named parameter` |
| `rich.layout.Layout.__init__` | `renderable` | `None` | `""` | `Different literal` |
| `rich.layout.Layout.__init__` | `name` | `None` | `""` | `Different literal` |
| `rich.live.Live.__init__` | `renderable` | `None` | `—` | `Required in Blood` |
| `rich.live.Live.__init__` | `console` | `None` | `rich.console.default_console()` | `Expression` |
| `rich.live.Live.__init__` | `refresh_per_second` | `4` | `4.0` | `Different literal` |
| `rich.live.Live.__init__` | `redirect_stdout` | `True` | `—` | `No named parameter` |
| `rich.live.Live.__init__` | `redirect_stderr` | `True` | `—` | `No named parameter` |
| `rich.live.Live.__init__` | `get_renderable` | `None` | `—` | `No named parameter` |
| `rich.logging.RichHandler.__init__` | `console` | `None` | `rich.console.default_console()` | `Expression` |
| `rich.logging.RichHandler.__init__` | `level` | `logging.NOTSET` | `0` | `Expression` |
| `rich.logging.RichHandler.__init__` | `tracebacks_theme` | `None` | `"ansi_dark"` | `Different literal` |
| `rich.logging.RichHandler.__init__` | `tracebacks_suppress` | `()` | `[]` | `Different literal` |
| `rich.logging.RichHandler.__init__` | `keywords` | `None` | `["GET","POST","HEAD","PUT","DELETE","OPTIONS","TRACE","PATCH"]` | `Different literal` |
| `rich.markdown.MarkdownContext.__init__` | `inline_code_lexer` | `None` | `""` | `Different literal` |
| `rich.markdown.Markdown.__init__` | `inline_code_theme` | `None` | `""` | `Different literal` |
| `rich.markdown.Markdown.__init__` | `inline_code_lexer` | `None` | `""` | `Different literal` |
| `rich.markdown.Markdown.__init__` | `justify` | `None` | `"left"` | `Different literal` |
| `rich.markup.escape` | `_escape` | `re.compile('(\\\\*)(\\[[a-z#/@][^[]*?])').sub` | `—` | `No named parameter` |
| `rich.markup.render` | `emoji_variant` | `None` | `""` | `Different literal` |
| `rich.padding.Padding.__init__` | `pad` | `(0, 0, 0, 0)` | `[0, 0, 0, 0]` | `Different literal` |
| `rich.panel.Panel.__init__` | `box` | `ROUNDED` | `rich.box.ROUNDED()` | `Expression` |
| `rich.panel.Panel.__init__` | `title` | `None` | `""` | `Different literal` |
| `rich.panel.Panel.__init__` | `subtitle` | `None` | `""` | `Different literal` |
| `rich.panel.Panel.__init__` | `safe_box` | `None` | `true` | `Different literal` |
| `rich.panel.Panel.__init__` | `style` | `'none'` | `""` | `Different literal` |
| `rich.panel.Panel.__init__` | `border_style` | `'none'` | `""` | `Different literal` |
| `rich.panel.Panel.__init__` | `padding` | `(0, 1)` | `[0, 1]` | `Different literal` |
| `rich.panel.Panel.fit` | `box` | `ROUNDED` | `rich.box.ROUNDED()` | `Expression` |
| `rich.panel.Panel.fit` | `title` | `None` | `""` | `Different literal` |
| `rich.panel.Panel.fit` | `subtitle` | `None` | `""` | `Different literal` |
| `rich.panel.Panel.fit` | `safe_box` | `None` | `true` | `Different literal` |
| `rich.panel.Panel.fit` | `style` | `'none'` | `""` | `Different literal` |
| `rich.panel.Panel.fit` | `border_style` | `'none'` | `""` | `Different literal` |
| `rich.panel.Panel.fit` | `padding` | `(0, 1)` | `[0, 1]` | `Different literal` |
| `rich.pretty.install` | `console` | `None` | `rich.console.default_console()` | `Expression` |
| `rich.pretty.Pretty.__init__` | `highlighter` | `None` | `—` | `No named parameter` |
| `rich.pretty.Pretty.__init__` | `justify` | `None` | `""` | `Different literal` |
| `rich.pretty.Pretty.__init__` | `overflow` | `None` | `"crop"` | `Different literal` |
| `rich.pretty.Pretty.__init__` | `insert_line` | `False` | `—` | `No named parameter` |
| `rich.pretty.pprint` | `console` | `None` | `—` | `No named parameter` |
| `rich.pretty.pprint` | `indent_guides` | `True` | `—` | `No named parameter` |
| `rich.pretty.pprint` | `max_length` | `None` | `—` | `No named parameter` |
| `rich.pretty.pprint` | `max_string` | `None` | `—` | `No named parameter` |
| `rich.pretty.pprint` | `max_depth` | `None` | `—` | `No named parameter` |
| `rich.pretty.pprint` | `expand_all` | `False` | `—` | `No named parameter` |
| `rich.progress.track` | `show_speed` | `True` | `—` | `No named parameter` |
| `rich.progress.track` | `disable` | `False` | `—` | `No named parameter` |
| `rich.progress.track` | `update_period` | `0.1` | `—` | `No named parameter` |
| `rich.progress.track` | `pulse_style` | `'bar.pulse'` | `—` | `No named parameter` |
| `rich.progress.track` | `finished_style` | `'bar.finished'` | `—` | `No named parameter` |
| `rich.progress.track` | `complete_style` | `'bar.complete'` | `—` | `No named parameter` |
| `rich.progress.track` | `style` | `'bar.back'` | `—` | `No named parameter` |
| `rich.progress.track` | `refresh_per_second` | `10` | `—` | `No named parameter` |
| `rich.progress.track` | `get_time` | `None` | `—` | `No named parameter` |
| `rich.progress.track` | `transient` | `False` | `—` | `No named parameter` |
| `rich.progress.track` | `console` | `None` | `—` | `No named parameter` |
| `rich.progress.track` | `auto_refresh` | `True` | `—` | `No named parameter` |
| `rich.progress.track` | `completed` | `0` | `—` | `No named parameter` |
| `rich.progress.track` | `total` | `None` | `—` | `No named parameter` |
| `rich.progress.wrap_file` | `auto_refresh` | `True` | `—` | `No named parameter` |
| `rich.progress.wrap_file` | `console` | `None` | `—` | `No named parameter` |
| `rich.progress.wrap_file` | `transient` | `False` | `—` | `No named parameter` |
| `rich.progress.wrap_file` | `get_time` | `None` | `—` | `No named parameter` |
| `rich.progress.wrap_file` | `refresh_per_second` | `10` | `—` | `No named parameter` |
| `rich.progress.wrap_file` | `style` | `'bar.back'` | `—` | `No named parameter` |
| `rich.progress.wrap_file` | `complete_style` | `'bar.complete'` | `—` | `No named parameter` |
| `rich.progress.wrap_file` | `finished_style` | `'bar.finished'` | `—` | `No named parameter` |
| `rich.progress.wrap_file` | `pulse_style` | `'bar.pulse'` | `—` | `No named parameter` |
| `rich.progress.wrap_file` | `disable` | `False` | `—` | `No named parameter` |
| `rich.progress.open` | `newline` | `None` | `—` | `No named parameter` |
| `rich.progress.open` | `errors` | `None` | `—` | `No named parameter` |
| `rich.progress.open` | `encoding` | `None` | `—` | `No named parameter` |
| `rich.progress.open` | `buffering` | `-1` | `—` | `No named parameter` |
| `rich.progress.open` | `total` | `None` | `—` | `No named parameter` |
| `rich.progress.open` | `auto_refresh` | `True` | `—` | `No named parameter` |
| `rich.progress.open` | `console` | `None` | `—` | `No named parameter` |
| `rich.progress.open` | `transient` | `False` | `—` | `No named parameter` |
| `rich.progress.open` | `get_time` | `None` | `—` | `No named parameter` |
| `rich.progress.open` | `refresh_per_second` | `10` | `—` | `No named parameter` |
| `rich.progress.open` | `style` | `'bar.back'` | `—` | `No named parameter` |
| `rich.progress.open` | `complete_style` | `'bar.complete'` | `—` | `No named parameter` |
| `rich.progress.open` | `finished_style` | `'bar.finished'` | `—` | `No named parameter` |
| `rich.progress.open` | `pulse_style` | `'bar.pulse'` | `—` | `No named parameter` |
| `rich.progress.open` | `disable` | `False` | `—` | `No named parameter` |
| `rich.progress.open` | `newline` | `None` | `—` | `No named parameter` |
| `rich.progress.open` | `errors` | `None` | `—` | `No named parameter` |
| `rich.progress.open` | `encoding` | `None` | `—` | `No named parameter` |
| `rich.progress.open` | `buffering` | `-1` | `—` | `No named parameter` |
| `rich.progress.open` | `total` | `None` | `—` | `No named parameter` |
| `rich.progress.open` | `auto_refresh` | `True` | `—` | `No named parameter` |
| `rich.progress.open` | `console` | `None` | `—` | `No named parameter` |
| `rich.progress.open` | `transient` | `False` | `—` | `No named parameter` |
| `rich.progress.open` | `get_time` | `None` | `—` | `No named parameter` |
| `rich.progress.open` | `refresh_per_second` | `10` | `—` | `No named parameter` |
| `rich.progress.open` | `style` | `'bar.back'` | `—` | `No named parameter` |
| `rich.progress.open` | `complete_style` | `'bar.complete'` | `—` | `No named parameter` |
| `rich.progress.open` | `finished_style` | `'bar.finished'` | `—` | `No named parameter` |
| `rich.progress.open` | `pulse_style` | `'bar.pulse'` | `—` | `No named parameter` |
| `rich.progress.open` | `disable` | `False` | `—` | `No named parameter` |
| `rich.progress.open` | `newline` | `None` | `—` | `No named parameter` |
| `rich.progress.open` | `errors` | `None` | `—` | `No named parameter` |
| `rich.progress.open` | `encoding` | `None` | `—` | `No named parameter` |
| `rich.progress.open` | `buffering` | `-1` | `—` | `No named parameter` |
| `rich.progress.open` | `total` | `None` | `—` | `No named parameter` |
| `rich.progress.open` | `auto_refresh` | `True` | `—` | `No named parameter` |
| `rich.progress.open` | `console` | `None` | `—` | `No named parameter` |
| `rich.progress.open` | `transient` | `False` | `—` | `No named parameter` |
| `rich.progress.open` | `get_time` | `None` | `—` | `No named parameter` |
| `rich.progress.open` | `refresh_per_second` | `10` | `—` | `No named parameter` |
| `rich.progress.open` | `style` | `'bar.back'` | `—` | `No named parameter` |
| `rich.progress.open` | `complete_style` | `'bar.complete'` | `—` | `No named parameter` |
| `rich.progress.open` | `finished_style` | `'bar.finished'` | `—` | `No named parameter` |
| `rich.progress.open` | `pulse_style` | `'bar.pulse'` | `—` | `No named parameter` |
| `rich.progress.open` | `disable` | `False` | `—` | `No named parameter` |
| `rich.progress.RenderableColumn.__init__` | `renderable` | `''` | `—` | `Required in Blood` |
| `rich.progress.Progress.__init__` | `console` | `None` | `rich.console.default_console()` | `Expression` |
| `rich.progress.Progress.__init__` | `refresh_per_second` | `10` | `10.0` | `Different literal` |
| `rich.progress.Progress.track` | `update_period` | `0.1` | `—` | `No named parameter` |
| `rich.progress.Progress.track` | `completed` | `0` | `0.0` | `Different literal` |
| `rich.progress.Progress.wrap_file` | `total` | `None` | `—` | `Required in Blood` |
| `rich.progress.Progress.wrap_file` | `task_id` | `None` | `—` | `No named parameter` |
| `rich.progress.Progress.open` | `newline` | `None` | `—` | `No named parameter` |
| `rich.progress.Progress.open` | `errors` | `None` | `—` | `No named parameter` |
| `rich.progress.Progress.open` | `encoding` | `None` | `—` | `No named parameter` |
| `rich.progress.Progress.open` | `buffering` | `-1` | `—` | `No named parameter` |
| `rich.progress.Progress.open` | `total` | `None` | `—` | `No named parameter` |
| `rich.progress.Progress.open` | `task_id` | `None` | `—` | `No named parameter` |
| `rich.progress.Progress.open` | `newline` | `None` | `—` | `No named parameter` |
| `rich.progress.Progress.open` | `errors` | `None` | `—` | `No named parameter` |
| `rich.progress.Progress.open` | `encoding` | `None` | `—` | `No named parameter` |
| `rich.progress.Progress.open` | `buffering` | `-1` | `—` | `No named parameter` |
| `rich.progress.Progress.open` | `total` | `None` | `—` | `No named parameter` |
| `rich.progress.Progress.open` | `task_id` | `None` | `—` | `No named parameter` |
| `rich.progress.Progress.open` | `newline` | `None` | `—` | `No named parameter` |
| `rich.progress.Progress.open` | `errors` | `None` | `—` | `No named parameter` |
| `rich.progress.Progress.open` | `encoding` | `None` | `—` | `No named parameter` |
| `rich.progress.Progress.open` | `buffering` | `-1` | `—` | `No named parameter` |
| `rich.progress.Progress.open` | `total` | `None` | `—` | `No named parameter` |
| `rich.progress.Progress.open` | `task_id` | `None` | `—` | `No named parameter` |
| `rich.progress.Progress.update` | `refresh` | `False` | `—` | `No named parameter` |
| `rich.progress.Progress.reset` | `completed` | `0` | `.None` | `Different literal` |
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
| `rich.prompt.PromptBase.get_input` | `stream` | `None` | `—` | `No named parameter` |
| `rich.prompt.PromptBase.__call__` | `stream` | `None` | `—` | `No named parameter` |
| `rich.prompt.PromptBase.__call__` | `stream` | `None` | `—` | `No named parameter` |
| `rich.prompt.PromptBase.__call__` | `default` | `...` | `—` | `Required in Blood` |
| `rich.prompt.PromptBase.__call__` | `stream` | `None` | `—` | `No named parameter` |
| `rich.repr.auto` | `angular` | `False` | `—` | `Required in Blood` |
| `rich.repr.auto` | `cls` | `None` | `—` | `No named parameter` |
| `rich.repr.auto` | `angular` | `None` | `—` | `Required in Blood` |
| `rich.repr.rich_repr` | `cls` | `None` | `—` | `No named parameter` |
| `rich.scope.render_scope` | `title` | `None` | `""` | `Different literal` |
| `rich.scope.render_scope` | `indent_guides` | `False` | `—` | `No named parameter` |
| `rich.scope.render_scope` | `max_length` | `None` | `—` | `No named parameter` |
| `rich.scope.render_scope` | `max_string` | `None` | `—` | `No named parameter` |
| `rich.scope.render_scope` | `max_depth` | `None` | `—` | `No named parameter` |
| `rich.scope.render_scope` | `overflow` | `None` | `—` | `No named parameter` |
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
| `rich.style.Style.on` | `meta` | `None` | `—` | `Required in Blood` |
| `rich.style.Style.get_html_style` | `theme` | `None` | `—` | `Required in Blood` |
| `rich.style.Style.update_link` | `link` | `None` | `""` | `Different literal` |
| `rich.style.Style.render` | `text` | `''` | `—` | `Required in Blood` |
| `rich.style.Style.render` | `color_system` | `ColorSystem.TRUECOLOR` | `—` | `Required in Blood` |
| `rich.syntax.Syntax.__init__` | `theme` | `DEFAULT_THEME` | `"monokai"` | `Expression` |
| `rich.syntax.Syntax.__init__` | `highlight_lines` | `None` | `[]` | `Different literal` |
| `rich.syntax.Syntax.__init__` | `background_color` | `None` | `""` | `Different literal` |
| `rich.syntax.Syntax.__init__` | `padding` | `0` | `[0]` | `Different literal` |
| `rich.syntax.Syntax.from_path` | `padding` | `0` | `—` | `No named parameter` |
| `rich.syntax.Syntax.from_path` | `indent_guides` | `False` | `—` | `No named parameter` |
| `rich.syntax.Syntax.from_path` | `background_color` | `None` | `—` | `No named parameter` |
| `rich.syntax.Syntax.from_path` | `word_wrap` | `False` | `—` | `No named parameter` |
| `rich.syntax.Syntax.from_path` | `tab_size` | `4` | `—` | `No named parameter` |
| `rich.syntax.Syntax.from_path` | `code_width` | `None` | `—` | `No named parameter` |
| `rich.syntax.Syntax.from_path` | `highlight_lines` | `None` | `—` | `No named parameter` |
| `rich.syntax.Syntax.from_path` | `start_line` | `1` | `—` | `No named parameter` |
| `rich.syntax.Syntax.from_path` | `line_range` | `None` | `—` | `No named parameter` |
| `rich.syntax.Syntax.from_path` | `line_numbers` | `False` | `—` | `No named parameter` |
| `rich.syntax.Syntax.from_path` | `dedent` | `False` | `—` | `No named parameter` |
| `rich.syntax.Syntax.from_path` | `theme` | `DEFAULT_THEME` | `—` | `No named parameter` |
| `rich.syntax.Syntax.from_path` | `lexer` | `None` | `—` | `No named parameter` |
| `rich.syntax.Syntax.from_path` | `encoding` | `'utf-8'` | `—` | `No named parameter` |
| `rich.syntax.Syntax.guess_lexer` | `code` | `None` | `""` | `Different literal` |
| `rich.syntax.Syntax.highlight` | `line_range` | `None` | `—` | `No named parameter` |
| `rich.syntax.Syntax.stylize_range` | `style_before` | `False` | `—` | `No named parameter` |
| `rich.table.Table.__init__` | `title` | `None` | `""` | `Different literal` |
| `rich.table.Table.__init__` | `caption` | `None` | `""` | `Different literal` |
| `rich.table.Table.__init__` | `box` | `box.HEAVY_HEAD` | `.Some(rich.box.HEAVY_HEAD())` | `Expression` |
| `rich.table.Table.__init__` | `safe_box` | `None` | `true` | `Different literal` |
| `rich.table.Table.__init__` | `padding` | `(0, 1)` | `[0,1]` | `Different literal` |
| `rich.table.Table.__init__` | `style` | `'none'` | `""` | `Different literal` |
| `rich.table.Table.__init__` | `row_styles` | `None` | `[]` | `Different literal` |
| `rich.table.Table.__init__` | `header_style` | `'table.header'` | `"bold"` | `Different literal` |
| `rich.table.Table.__init__` | `footer_style` | `'table.footer'` | `"bold"` | `Different literal` |
| `rich.table.Table.__init__` | `border_style` | `None` | `""` | `Different literal` |
| `rich.table.Table.__init__` | `title_style` | `None` | `"italic"` | `Different literal` |
| `rich.table.Table.__init__` | `caption_style` | `None` | `"italic"` | `Different literal` |
| `rich.table.Table.grid` | `padding` | `0` | `[0]` | `Different literal` |
| `rich.table.Table.add_column` | `header_style` | `None` | `""` | `Different literal` |
| `rich.table.Table.add_column` | `highlight` | `None` | `false` | `Different literal` |
| `rich.table.Table.add_column` | `footer_style` | `None` | `""` | `Different literal` |
| `rich.table.Table.add_column` | `style` | `None` | `""` | `Different literal` |
| `rich.table.Table.add_row` | `style` | `None` | `""` | `Different literal` |
| `rich.text.Text.__init__` | `justify` | `None` | `""` | `Different literal` |
| `rich.text.Text.__init__` | `overflow` | `None` | `""` | `Different literal` |
| `rich.text.Text.__init__` | `no_wrap` | `None` | `false` | `Different literal` |
| `rich.text.Text.__init__` | `tab_size` | `None` | `8` | `Different literal` |
| `rich.text.Text.__init__` | `spans` | `None` | `[]` | `Different literal` |
| `rich.text.Text.from_markup` | `emoji_variant` | `None` | `""` | `Different literal` |
| `rich.text.Text.from_markup` | `justify` | `None` | `""` | `Different literal` |
| `rich.text.Text.from_markup` | `overflow` | `None` | `""` | `Different literal` |
| `rich.text.Text.from_ansi` | `justify` | `None` | `""` | `Different literal` |
| `rich.text.Text.from_ansi` | `overflow` | `None` | `""` | `Different literal` |
| `rich.text.Text.from_ansi` | `no_wrap` | `None` | `false` | `Different literal` |
| `rich.text.Text.styled` | `justify` | `None` | `""` | `Different literal` |
| `rich.text.Text.styled` | `overflow` | `None` | `""` | `Different literal` |
| `rich.text.Text.assemble` | `justify` | `None` | `""` | `Different literal` |
| `rich.text.Text.assemble` | `overflow` | `None` | `""` | `Different literal` |
| `rich.text.Text.assemble` | `no_wrap` | `None` | `false` | `Different literal` |
| `rich.text.Text.assemble` | `meta` | `None` | `Map.new()` | `Expression` |
| `rich.text.Text.on` | `meta` | `None` | `—` | `Required in Blood` |
| `rich.text.Text.highlight_regex` | `style` | `None` | `""` | `Different literal` |
| `rich.text.Text.expand_tabs` | `tab_size` | `None` | `—` | `Required in Blood` |
| `rich.text.Text.truncate` | `overflow` | `None` | `""` | `Different literal` |
| `rich.text.Text.append` | `style` | `None` | `""` | `Different literal` |
| `rich.text.Text.wrap` | `justify` | `None` | `—` | `Required in Blood` |
| `rich.text.Text.wrap` | `overflow` | `None` | `—` | `Required in Blood` |
| `rich.text.Text.wrap` | `tab_size` | `8` | `—` | `Required in Blood` |
| `rich.text.Text.wrap` | `no_wrap` | `None` | `—` | `Required in Blood` |
| `rich.theme.Theme.__init__` | `styles` | `None` | `—` | `Required in Blood` |
| `rich.theme.Theme.from_file` | `source` | `None` | `—` | `No named parameter` |
| `rich.theme.Theme.read` | `encoding` | `None` | `—` | `No named parameter` |
| `rich.traceback.install` | `console` | `None` | `rich.console.default_console()` | `Expression` |
| `rich.traceback.install` | `theme` | `None` | `"ansi_dark"` | `Different literal` |
| `rich.traceback.install` | `locals_max_length` | `LOCALS_MAX_LENGTH` | `10` | `Expression` |
| `rich.traceback.install` | `locals_max_string` | `LOCALS_MAX_STRING` | `80` | `Expression` |
| `rich.traceback.install` | `locals_hide_sunder` | `None` | `false` | `Different literal` |
| `rich.traceback.install` | `locals_overflow` | `None` | `""` | `Different literal` |
| `rich.traceback.install` | `suppress` | `()` | `[]` | `Different literal` |
| `rich.traceback.Traceback.__init__` | `trace` | `None` | `—` | `Required in Blood` |
| `rich.traceback.Traceback.__init__` | `theme` | `None` | `"ansi_dark"` | `Different literal` |
| `rich.traceback.Traceback.__init__` | `locals_max_length` | `LOCALS_MAX_LENGTH` | `10` | `Expression` |
| `rich.traceback.Traceback.__init__` | `locals_max_string` | `LOCALS_MAX_STRING` | `80` | `Expression` |
| `rich.traceback.Traceback.__init__` | `locals_overlow` | `None` | `""` | `Different literal` |
| `rich.traceback.Traceback.__init__` | `suppress` | `()` | `[]` | `Different literal` |
| `rich.traceback.Traceback.from_exception` | `theme` | `None` | `"ansi_dark"` | `Different literal` |
| `rich.traceback.Traceback.from_exception` | `locals_max_length` | `LOCALS_MAX_LENGTH` | `10` | `Expression` |
| `rich.traceback.Traceback.from_exception` | `locals_max_string` | `LOCALS_MAX_STRING` | `80` | `Expression` |
| `rich.traceback.Traceback.from_exception` | `locals_overflow` | `None` | `—` | `No named parameter` |
| `rich.traceback.Traceback.from_exception` | `suppress` | `()` | `[]` | `Different literal` |
| `rich.traceback.Traceback.extract` | `show_locals` | `False` | `—` | `No named parameter` |
| `rich.traceback.Traceback.extract` | `locals_max_length` | `LOCALS_MAX_LENGTH` | `—` | `No named parameter` |
| `rich.traceback.Traceback.extract` | `locals_max_string` | `LOCALS_MAX_STRING` | `—` | `No named parameter` |
| `rich.traceback.Traceback.extract` | `locals_max_depth` | `None` | `—` | `No named parameter` |
| `rich.traceback.Traceback.extract` | `locals_hide_dunder` | `True` | `—` | `No named parameter` |
| `rich.traceback.Traceback.extract` | `locals_hide_sunder` | `False` | `—` | `No named parameter` |
| `rich.traceback.Traceback.extract` | `_visited_exceptions` | `None` | `—` | `No named parameter` |
| `rich.tree.Tree.add` | `style` | `None` | `""` | `Different literal` |
| `rich.tree.Tree.add` | `guide_style` | `None` | `""` | `Different literal` |
