# Public name review

Source declarations matched by spelling only. Properties, inheritance, constructors, defaults, generated methods and dynamic behavior still need manual review. See api.json for signatures.

| Module | Found | Unmatched |
|---|---:|---|
| rich | 5 | `load_ipython_extension` |
| rich.abc | 1 | `RichRenderable.__subclasshook__` |
| rich.align | 11 | `AlignMethod`, `VerticalAlignMethod`, `Align.__repr__`, `VerticalCenter.__repr__` |
| rich.ansi | 5 | `re_ansi` |
| rich.bar | 8 |  |
| rich.box | 30 |  |
| rich.cells | 12 |  |
| rich.color | 38 |  |
| rich.color_triplet | 7 |  |
| rich.columns | 4 |  |
| rich.console | 128 | `HighlighterType`, `JustifyMethod`, `OverflowMethod`, `ConsoleOptions.copy`, `RichCast`, `RichCast.__rich__`, `RenderableType`, `RenderResult`, `get_windows_console_features`, `detect_legacy_windows` |
| rich.constrain | 4 |  |
| rich.containers | 20 | `T` |
| rich.control | 18 |  |
| rich.default_styles | 1 |  |
| rich.diagnose | 1 |  |
| rich.emoji | 8 | `EmojiVariant` |
| rich.errors | 9 |  |
| rich.file_proxy | 7 | `FileProxy.__getattr__` |
| rich.filesize | 2 |  |
| rich.highlighter | 21 |  |
| rich.json | 4 |  |
| rich.jupyter | 6 |  |
| rich.layout | 38 |  |
| rich.live | 12 |  |
| rich.live_render | 7 | `VerticalOverflowMethod` |
| rich.logging | 5 | `RichHandler.KEYWORDS`, `RichHandler.HIGHLIGHTER_CLASS`, `RichHandler.__init__` |
| rich.markdown | 90 |  |
| rich.markup | 9 |  |
| rich.measure | 10 |  |
| rich.padding | 6 | `PaddingDimensions`, `Padding.__repr__` |
| rich.pager | 4 |  |
| rich.palette | 5 |  |
| rich.panel | 5 |  |
| rich.pretty | 23 | `install`, `Pretty.__rich_measure__` |
| rich.progress | 97 | `ProgressType`, `GetTimeCallable` |
| rich.progress_bar | 8 |  |
| rich.prompt | 30 | `PromptType`, `DefaultType`, `PromptBase.response_type`, `Prompt.response_type`, `IntPrompt.response_type`, `IntPrompt.validate_error_message`, `FloatPrompt.response_type`, `FloatPrompt.validate_error_message`, `Confirm.response_type`, `Confirm.validate_error_message` |
| rich.protocol | 2 |  |
| rich.region | 5 |  |
| rich.repr | 8 | `T`, `Result` |
| rich.rule | 5 |  |
| rich.scope | 1 |  |
| rich.screen | 4 |  |
| rich.segment | 51 |  |
| rich.spinner | 6 |  |
| rich.status | 10 |  |
| rich.style | 52 | `StyleType`, `Style.copy` |
| rich.styled | 4 |  |
| rich.syntax | 26 | `TokenType`, `ANSI_LIGHT`, `ANSI_DARK`, `RICH_SYNTAX_THEMES`, `SyntaxPosition`, `PaddingProperty`, `PaddingProperty.__get__`, `PaddingProperty.__set__` |
| rich.table | 36 | `Column.copy` |
| rich.terminal_theme | 7 |  |
| rich.text | 66 | `TextType`, `GetStyleCallable`, `Text.copy` |
| rich.theme | 11 |  |
| rich.themes | 1 |  |
| rich.traceback | 25 | `install`, `Stack.syntax_error`, `PathHighlighter.highlights`, `Traceback.LEXERS`, `Traceback.__init__` |
| rich.tree | 7 | `GuideType` |
