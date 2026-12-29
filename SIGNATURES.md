# Parameter review

This comparison removes receivers and maps Python initializers to Blood companion constructors. It compares parameter spelling and order. Struct literals, overloaded calls, defaults, keyword constraints, properties, types, effects and return behavior require separate review against api.json.

- Different count — 98
- Different names or order — 1
- No function — 51
- Same names — 506

| Callable | Python parameters | Blood parameters | Review |
|---|---|---|---|
| `rich.reconfigure` | `args`, `kwargs` | `console` | Different count |
| `rich.print` | `objects`, `sep`, `end`, `file`, `flush` | `objects`, `config` | Different count |
| `rich.print_json` | `json`, `data`, `indent`, `highlight`, `skip_keys`, `ensure_ascii`, `check_circular`, `allow_nan`, `default`, `sort_keys` | `json` | Different count |
| `rich.inspect` | `obj`, `console`, `title`, `help`, `methods`, `docs`, `private`, `dunder`, `sort`, `all`, `value` | `obj` | Different count |
| `rich.abc.RichRenderable.__subclasshook__` | `other` | — | No function |
| `rich.align.Align.__repr__` | — | — | No function |
| `rich.align.Align.left` | `renderable`, `style`, `vertical`, `pad`, `width`, `height` | `renderable`, `options` | Different count |
| `rich.align.Align.center` | `renderable`, `style`, `vertical`, `pad`, `width`, `height` | `renderable`, `options` | Different count |
| `rich.align.Align.right` | `renderable`, `style`, `vertical`, `pad`, `width`, `height` | `renderable`, `options` | Different count |
| `rich.align.VerticalCenter.__repr__` | — | — | No function |
| `rich.columns.Columns.__init__` | `renderables`, `padding`, `width`, `expand`, `equal`, `column_first`, `right_to_left`, `align`, `title` | `renderables`, `options` | Different count |
| `rich.console.ConsoleOptions.copy` | — | — | No function |
| `rich.console.ConsoleOptions.update` | `width`, `min_width`, `max_width`, `justify`, `overflow`, `no_wrap`, `highlight`, `markup`, `height` | `changes` | Different count |
| `rich.console.RichCast.__rich__` | — | — | No function |
| `rich.console.Capture.__exit__` | `exc_type`, `exc_val`, `exc_tb` | — | Different count |
| `rich.console.ThemeContext.__exit__` | `exc_type`, `exc_val`, `exc_tb` | — | Different count |
| `rich.console.PagerContext.__exit__` | `exc_type`, `exc_val`, `exc_tb` | — | Different count |
| `rich.console.ScreenContext.__init__` | `console`, `hide_cursor`, `style` | `console`, `hide_cursor` | Different count |
| `rich.console.ScreenContext.update` | `renderables`, `style` | `renderable` | Different count |
| `rich.console.ScreenContext.__exit__` | `exc_type`, `exc_val`, `exc_tb` | — | Different count |
| `rich.console.Group.renderables` | — | — | No function |
| `rich.console.group` | `fit` | `renderables`, `fit` | Different count |
| `rich.console.get_windows_console_features` | — | — | No function |
| `rich.console.detect_legacy_windows` | — | — | No function |
| `rich.console.Console.__init__` | `color_system`, `force_terminal`, `force_jupyter`, `force_interactive`, `soft_wrap`, `theme`, `stderr`, `file`, `quiet`, `width`, `height`, `style`, `no_color`, `tab_size`, `record`, `markup`, `emoji`, `emoji_variant`, `highlight`, `log_time`, `log_path`, `log_time_format`, `highlighter`, `legacy_windows`, `safe_box`, `get_datetime`, `get_time`, `_environ` | `settings` | Different count |
| `rich.console.Console.file` | — | — | No function |
| `rich.console.Console.file` | `new_file` | — | No function |
| `rich.console.Console.__exit__` | `exc_type`, `exc_value`, `traceback` | — | Different count |
| `rich.console.Console.color_system` | — | — | No function |
| `rich.console.Console.encoding` | — | — | No function |
| `rich.console.Console.size` | `new_size` | — | Different count |
| `rich.console.Console.width` | — | — | No function |
| `rich.console.Console.width` | `width` | — | No function |
| `rich.console.Console.height` | — | — | No function |
| `rich.console.Console.height` | `height` | — | No function |
| `rich.console.Console.status` | `status`, `spinner`, `spinner_style`, `speed`, `refresh_per_second` | `status` | Different count |
| `rich.console.Console.screen` | `hide_cursor`, `style` | `hide_cursor` | Different count |
| `rich.console.Console.measure` | `renderable`, `options` | `renderable` | Different count |
| `rich.console.Console.render` | `renderable`, `options` | `text` | Different count |
| `rich.console.Console.render_str` | `text`, `style`, `justify`, `overflow`, `emoji`, `markup`, `highlight`, `highlighter` | `text`, `config` | Different count |
| `rich.console.Console.rule` | `title`, `characters`, `style`, `align` | `title` | Different count |
| `rich.console.Console.out` | `objects`, `sep`, `end`, `style`, `highlight` | `text` | Different count |
| `rich.console.Console.print` | `objects`, `sep`, `end`, `style`, `justify`, `overflow`, `no_wrap`, `emoji`, `markup`, `highlight`, `width`, `height`, `crop`, `soft_wrap`, `new_line_start` | `objects`, `config` | Different count |
| `rich.console.Console.print_json` | `json`, `data`, `indent`, `highlight`, `skip_keys`, `ensure_ascii`, `check_circular`, `allow_nan`, `default`, `sort_keys` | `json` | Different count |
| `rich.console.Console.update_screen` | `renderable`, `region`, `options` | `renderable`, `region` | Different count |
| `rich.console.Console.print_exception` | `width`, `extra_lines`, `theme`, `word_wrap`, `show_locals`, `suppress`, `max_frames` | `traceback` | Different count |
| `rich.console.Console.log` | `objects`, `sep`, `end`, `style`, `justify`, `emoji`, `markup`, `highlight`, `log_locals`, `_stack_offset` | `message` | Different count |
| `rich.console.Console.input` | `prompt`, `markup`, `emoji`, `password`, `stream` | `prompt` | Different count |
| `rich.console.Console.export_svg` | `title`, `theme`, `clear`, `code_format`, `font_aspect_ratio`, `unique_id` | `title`, `theme`, `clear`, `unique_id` | Different count |
| `rich.console.Console.save_svg` | `path`, `title`, `theme`, `clear`, `code_format`, `font_aspect_ratio`, `unique_id` | `path`, `title`, `theme`, `clear`, `unique_id` | Different count |
| `rich.control.strip_control_codes` | `text`, `_translate_table` | `text` | Different count |
| `rich.control.escape_control_codes` | `text`, `_translate_table` | `text` | Different count |
| `rich.file_proxy.FileProxy.__getattr__` | `name` | — | No function |
| `rich.json.JSON.__init__` | `json`, `indent`, `highlight`, `skip_keys`, `ensure_ascii`, `check_circular`, `allow_nan`, `default`, `sort_keys` | `json`, `indent`, `highlight`, `ensure_ascii` | Different count |
| `rich.json.JSON.from_data` | `data`, `indent`, `highlight`, `skip_keys`, `ensure_ascii`, `check_circular`, `allow_nan`, `default`, `sort_keys` | `data`, `indent`, `highlight`, `ensure_ascii` | Different count |
| `rich.jupyter.print` | `args`, `kwargs` | `value` | Different count |
| `rich.layout.Layout.__init__` | `renderable`, `name`, `size`, `minimum_size`, `ratio`, `visible` | `renderable`, `options` | Different count |
| `rich.layout.Layout.renderable` | — | — | No function |
| `rich.layout.Layout.children` | — | — | No function |
| `rich.layout.Layout.map` | — | — | No function |
| `rich.live.Live.__init__` | `renderable`, `console`, `screen`, `auto_refresh`, `refresh_per_second`, `transient`, `redirect_stdout`, `redirect_stderr`, `vertical_overflow`, `get_renderable` | `renderable`, `options` | Different count |
| `rich.live.Live.is_started` | — | — | No function |
| `rich.live.Live.__exit__` | `exc_type`, `exc_val`, `exc_tb` | — | Different count |
| `rich.live.Live.renderable` | — | — | No function |
| `rich.live_render.LiveRender.last_render_height` | — | — | No function |
| `rich.logging.RichHandler.__init__` | `level`, `console`, `show_time`, `omit_repeated_times`, `show_level`, `show_path`, `enable_link_path`, `highlighter`, `markup`, `rich_tracebacks`, `tracebacks_width`, `tracebacks_code_width`, `tracebacks_extra_lines`, `tracebacks_theme`, `tracebacks_word_wrap`, `tracebacks_show_locals`, `tracebacks_suppress`, `tracebacks_max_frames`, `locals_max_length`, `locals_max_string`, `log_time_format`, `keywords` | — | No function |
| `rich.logging.RichHandler.render` | `record`, `traceback`, `message_renderable` | `record`, `message_renderable` | Different count |
| `rich.markdown.MarkdownContext.on_text` | `text`, `node_type` | `text` | Different count |
| `rich.markdown.Markdown.__init__` | `markup`, `code_theme`, `justify`, `style`, `hyperlinks`, `inline_code_lexer`, `inline_code_theme` | `markup`, `options` | Different count |
| `rich.markup.escape` | `markup`, `_escape` | `markup` | Different count |
| `rich.padding.Padding.__init__` | `renderable`, `pad`, `style`, `expand` | `renderable`, `pad` | Different count |
| `rich.padding.Padding.__repr__` | — | — | No function |
| `rich.pager.Pager.show` | `content` | — | Different count |
| `rich.panel.Panel.__init__` | `renderable`, `box`, `title`, `title_align`, `subtitle`, `subtitle_align`, `safe_box`, `expand`, `style`, `border_style`, `width`, `height`, `padding`, `highlight` | `renderable`, `options` | Different count |
| `rich.panel.Panel.fit` | `renderable`, `box`, `title`, `title_align`, `subtitle`, `subtitle_align`, `safe_box`, `style`, `border_style`, `width`, `height`, `padding`, `highlight` | `renderable`, `options` | Different count |
| `rich.pretty.install` | `console`, `overflow`, `crop`, `indent_guides`, `max_length`, `max_string`, `max_depth`, `expand_all` | — | No function |
| `rich.pretty.Pretty.__init__` | `_object`, `highlighter`, `indent_size`, `justify`, `overflow`, `no_wrap`, `indent_guides`, `max_length`, `max_string`, `max_depth`, `expand_all`, `margin`, `insert_line` | `object`, `options` | Different count |
| `rich.pretty.Pretty.__rich_measure__` | `console`, `options` | — | No function |
| `rich.pretty.traverse` | `_object`, `max_length`, `max_string`, `max_depth` | `object` | Different count |
| `rich.pretty.pretty_repr` | `_object`, `max_width`, `indent_size`, `max_length`, `max_string`, `max_depth`, `expand_all` | `object`, `max_width`, `indent_size`, `expand_all` | Different count |
| `rich.pretty.pprint` | `_object`, `console`, `indent_guides`, `max_length`, `max_string`, `max_depth`, `expand_all` | `object` | Different count |
| `rich.progress.track` | `sequence`, `description`, `total`, `completed`, `auto_refresh`, `console`, `transient`, `get_time`, `refresh_per_second`, `style`, `complete_style`, `finished_style`, `pulse_style`, `update_period`, `disable`, `show_speed` | `sequence`, `description` | Different count |
| `rich.progress.wrap_file` | `file`, `total`, `description`, `auto_refresh`, `console`, `transient`, `get_time`, `refresh_per_second`, `style`, `complete_style`, `finished_style`, `pulse_style`, `disable` | `file`, `total`, `description` | Different count |
| `rich.progress.open` | `file`, `mode`, `buffering`, `encoding`, `errors`, `newline`, `total`, `description`, `auto_refresh`, `console`, `transient`, `get_time`, `refresh_per_second`, `style`, `complete_style`, `finished_style`, `pulse_style`, `disable` | `file`, `mode`, `description` | Different count |
| `rich.progress.open` | `file`, `mode`, `buffering`, `encoding`, `errors`, `newline`, `total`, `description`, `auto_refresh`, `console`, `transient`, `get_time`, `refresh_per_second`, `style`, `complete_style`, `finished_style`, `pulse_style`, `disable` | `file`, `mode`, `description` | Different count |
| `rich.progress.open` | `file`, `mode`, `buffering`, `encoding`, `errors`, `newline`, `total`, `description`, `auto_refresh`, `console`, `transient`, `get_time`, `refresh_per_second`, `style`, `complete_style`, `finished_style`, `pulse_style`, `disable` | `file`, `mode`, `description` | Different count |
| `rich.progress.TaskProgressColumn.__init__` | `text_format`, `text_format_no_percentage`, `style`, `justify`, `markup`, `highlighter`, `table_column`, `show_speed` | — | Different count |
| `rich.progress.Progress.__init__` | `columns`, `console`, `auto_refresh`, `refresh_per_second`, `speed_estimate_period`, `transient`, `redirect_stdout`, `redirect_stderr`, `get_time`, `disable`, `expand` | — | Different count |
| `rich.progress.Progress.console` | — | — | No function |
| `rich.progress.Progress.tasks` | — | — | No function |
| `rich.progress.Progress.__exit__` | `exc_type`, `exc_val`, `exc_tb` | — | Different count |
| `rich.progress.Progress.track` | `sequence`, `total`, `completed`, `task_id`, `description`, `update_period` | `sequence`, `total`, `completed`, `task_id`, `description` | Different count |
| `rich.progress.Progress.wrap_file` | `file`, `total`, `task_id`, `description` | `file`, `total`, `description` | Different count |
| `rich.progress.Progress.open` | `file`, `mode`, `buffering`, `encoding`, `errors`, `newline`, `total`, `task_id`, `description` | `file`, `mode`, `description` | Different count |
| `rich.progress.Progress.open` | `file`, `mode`, `buffering`, `encoding`, `errors`, `newline`, `total`, `task_id`, `description` | `file`, `mode`, `description` | Different count |
| `rich.progress.Progress.open` | `file`, `mode`, `buffering`, `encoding`, `errors`, `newline`, `total`, `task_id`, `description` | `file`, `mode`, `description` | Different count |
| `rich.progress.Progress.update` | `task_id`, `total`, `completed`, `advance`, `description`, `visible`, `refresh`, `fields` | `task_id`, `changes` | Different count |
| `rich.progress.Progress.reset` | `task_id`, `start`, `total`, `completed`, `visible`, `description`, `fields` | `task_id`, `start`, `changes` | Different count |
| `rich.progress.Progress.add_task` | `description`, `start`, `total`, `completed`, `visible`, `fields` | `description`, `start`, `total`, `completed`, `visible` | Different count |
| `rich.prompt.PromptBase.ask` | `prompt`, `console`, `password`, `choices`, `case_sensitive`, `show_default`, `show_choices`, `default`, `stream` | `prompt`, `default` | Different count |
| `rich.prompt.PromptBase.ask` | `prompt`, `console`, `password`, `choices`, `case_sensitive`, `show_default`, `show_choices`, `stream` | `prompt`, `default` | Different count |
| `rich.prompt.PromptBase.ask` | `prompt`, `console`, `password`, `choices`, `case_sensitive`, `show_default`, `show_choices`, `default`, `stream` | `prompt`, `default` | Different count |
| `rich.prompt.PromptBase.get_input` | `console`, `prompt`, `password`, `stream` | `console`, `prompt`, `password` | Different count |
| `rich.prompt.PromptBase.__call__` | `stream` | `default` | Different names or order |
| `rich.prompt.PromptBase.__call__` | `default`, `stream` | `default` | Different count |
| `rich.prompt.PromptBase.__call__` | `default`, `stream` | `default` | Different count |
| `rich.repr.auto` | — | `name`, `object`, `angular` | Different count |
| `rich.repr.auto` | `angular` | `name`, `object`, `angular` | Different count |
| `rich.repr.auto` | `angular` | `name`, `object`, `angular` | Different count |
| `rich.repr.rich_repr` | — | `name`, `args`, `angular` | Different count |
| `rich.repr.rich_repr` | `angular` | `name`, `args`, `angular` | Different count |
| `rich.repr.rich_repr` | `angular` | `name`, `args`, `angular` | Different count |
| `rich.scope.render_scope` | `scope`, `title`, `sort_keys`, `indent_guides`, `max_length`, `max_string`, `max_depth`, `overflow` | `scope`, `title`, `sort_keys` | Different count |
| `rich.status.Status.__init__` | `status`, `console`, `spinner`, `spinner_style`, `speed`, `refresh_per_second` | `status`, `spinner`, `spinner_style`, `speed` | Different count |
| `rich.status.Status.renderable` | — | — | No function |
| `rich.status.Status.__exit__` | `exc_type`, `exc_val`, `exc_tb` | — | Different count |
| `rich.style.Style.color` | — | — | No function |
| `rich.style.Style.bgcolor` | — | — | No function |
| `rich.style.Style.link` | — | — | No function |
| `rich.style.Style.meta` | — | — | No function |
| `rich.style.Style.copy` | — | — | No function |
| `rich.syntax.PaddingProperty.__get__` | `obj`, `objtype` | — | No function |
| `rich.syntax.PaddingProperty.__set__` | `obj`, `padding` | — | No function |
| `rich.syntax.Syntax.__init__` | `code`, `lexer`, `theme`, `dedent`, `line_numbers`, `start_line`, `line_range`, `highlight_lines`, `code_width`, `tab_size`, `word_wrap`, `background_color`, `indent_guides`, `padding` | `code`, `lexer`, `options` | Different count |
| `rich.syntax.Syntax.from_path` | `path`, `encoding`, `lexer`, `theme`, `dedent`, `line_numbers`, `line_range`, `start_line`, `highlight_lines`, `code_width`, `tab_size`, `word_wrap`, `background_color`, `indent_guides`, `padding` | `path` | Different count |
| `rich.syntax.Syntax.lexer` | — | — | No function |
| `rich.syntax.Syntax.highlight` | `code`, `line_range` | `code` | Different count |
| `rich.syntax.Syntax.stylize_range` | `style`, `start`, `end`, `style_before` | `style`, `start`, `end` | Different count |
| `rich.table.Column.copy` | — | — | No function |
| `rich.table.Column.cells` | — | — | No function |
| `rich.table.Table.__init__` | `headers`, `title`, `caption`, `width`, `min_width`, `box`, `safe_box`, `padding`, `collapse_padding`, `pad_edge`, `expand`, `show_header`, `show_footer`, `show_edge`, `show_lines`, `leading`, `style`, `row_styles`, `header_style`, `footer_style`, `border_style`, `title_style`, `caption_style`, `title_justify`, `caption_justify`, `highlight` | `headers`, `settings` | Different count |
| `rich.table.Table.expand` | — | — | No function |
| `rich.table.Table.expand` | `expand` | — | No function |
| `rich.table.Table.padding` | — | — | No function |
| `rich.table.Table.padding` | `padding` | — | No function |
| `rich.table.Table.add_column` | `header`, `footer`, `header_style`, `highlight`, `footer_style`, `style`, `justify`, `vertical`, `overflow`, `width`, `min_width`, `max_width`, `ratio`, `no_wrap` | `header`, `config` | Different count |
| `rich.table.Table.add_row` | `renderables`, `style`, `end_section` | `renderables`, `options` | Different count |
| `rich.text.Text.plain` | — | — | No function |
| `rich.text.Text.plain` | `new_text` | — | No function |
| `rich.text.Text.spans` | — | — | No function |
| `rich.text.Text.spans` | `spans` | — | No function |
| `rich.text.Text.copy` | — | — | No function |
| `rich.theme.Theme.from_file` | `config_file`, `source`, `inherit` | `config_file`, `inherit` | Different count |
| `rich.theme.Theme.read` | `path`, `inherit`, `encoding` | `path`, `inherit` | Different count |
| `rich.traceback.install` | `console`, `width`, `code_width`, `extra_lines`, `theme`, `word_wrap`, `show_locals`, `locals_max_length`, `locals_max_string`, `locals_max_depth`, `locals_hide_dunder`, `locals_hide_sunder`, `locals_overflow`, `indent_guides`, `suppress`, `max_frames` | — | No function |
| `rich.traceback.Traceback.__init__` | `trace`, `width`, `code_width`, `extra_lines`, `theme`, `word_wrap`, `show_locals`, `locals_max_length`, `locals_max_string`, `locals_max_depth`, `locals_hide_dunder`, `locals_hide_sunder`, `locals_overlow`, `indent_guides`, `suppress`, `max_frames` | — | No function |
| `rich.traceback.Traceback.from_exception` | `exc_type`, `exc_value`, `traceback`, `width`, `code_width`, `extra_lines`, `theme`, `word_wrap`, `show_locals`, `locals_max_length`, `locals_max_string`, `locals_max_depth`, `locals_hide_dunder`, `locals_hide_sunder`, `locals_overflow`, `indent_guides`, `suppress`, `max_frames` | `exc_type`, `exc_value`, `traceback` | Different count |
| `rich.traceback.Traceback.extract` | `exc_type`, `exc_value`, `traceback`, `show_locals`, `locals_max_length`, `locals_max_string`, `locals_max_depth`, `locals_hide_dunder`, `locals_hide_sunder`, `_visited_exceptions` | `exc_type`, `exc_value`, `traceback` | Different count |
| `rich.tree.Tree.__init__` | `label`, `style`, `guide_style`, `expanded`, `highlight`, `hide_root` | `label`, `options` | Different count |
| `rich.tree.Tree.add` | `label`, `style`, `guide_style`, `expanded`, `highlight` | `label`, `options` | Different count |
