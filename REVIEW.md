# Public name review

Source declarations matched by spelling only. Properties, inheritance, constructors, defaults, generated methods and dynamic behavior still need manual review. See api.json for signatures.

| Module | Found | Unmatched |
|---|---:|---|
| rich | 6 |  |
| rich.abc | 1 | `RichRenderable.__subclasshook__` |
| rich.align | 15 |  |
| rich.ansi | 6 |  |
| rich.bar | 8 |  |
| rich.box | 30 |  |
| rich.cells | 12 |  |
| rich.color | 38 |  |
| rich.color_triplet | 7 |  |
| rich.columns | 4 |  |
| rich.console | 132 | `HighlighterType`, `ConsoleOptions.copy`, `RichCast`, `RichCast.__rich__`, `RenderableType`, `RenderResult` |
| rich.constrain | 4 |  |
| rich.containers | 20 | `T` |
| rich.control | 18 |  |
| rich.default_styles | 1 |  |
| rich.diagnose | 1 |  |
| rich.emoji | 9 |  |
| rich.errors | 9 |  |
| rich.file_proxy | 7 | `FileProxy.__getattr__` |
| rich.filesize | 2 |  |
| rich.highlighter | 21 |  |
| rich.json | 4 |  |
| rich.jupyter | 6 |  |
| rich.layout | 38 |  |
| rich.live | 12 |  |
| rich.live_render | 8 |  |
| rich.logging | 8 |  |
| rich.markdown | 90 |  |
| rich.markup | 9 |  |
| rich.measure | 10 |  |
| rich.padding | 7 | `PaddingDimensions` |
| rich.pager | 4 |  |
| rich.palette | 5 |  |
| rich.panel | 5 |  |
| rich.pretty | 25 |  |
| rich.progress | 97 | `ProgressType`, `GetTimeCallable` |
| rich.progress_bar | 8 |  |
| rich.prompt | 38 | `PromptType`, `DefaultType` |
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
| rich.syntax | 32 | `TokenType`, `SyntaxPosition` |
| rich.table | 36 | `Column.copy` |
| rich.terminal_theme | 7 |  |
| rich.text | 66 | `TextType`, `GetStyleCallable`, `Text.copy` |
| rich.theme | 11 |  |
| rich.themes | 1 |  |
| rich.traceback | 30 |  |
| rich.tree | 7 | `GuideType` |
