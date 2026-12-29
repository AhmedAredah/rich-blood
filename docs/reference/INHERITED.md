# Inherited Rich declarations

This check resolves Rich-defined parents, removes overridden members and compares native spellings. It excludes inherited Python standard library methods. A name match alone does not establish runtime parity.

| Class | Inherited names | Unmatched |
|---|---:|---|
| `rich._inspect.Inspect` | 1 |  |
| `rich.align.Align` | 1 |  |
| `rich.align.VerticalCenter` | 1 |  |
| `rich.bar.Bar` | 1 |  |
| `rich.columns.Columns` | 1 |  |
| `rich.constrain.Constrain` | 1 |  |
| `rich.emoji.Emoji` | 1 |  |
| `rich.highlighter.ISO8601Highlighter` | 2 |  |
| `rich.highlighter.JSONHighlighter` | 1 |  |
| `rich.highlighter.NullHighlighter` | 1 |  |
| `rich.highlighter.RegexHighlighter` | 1 |  |
| `rich.highlighter.ReprHighlighter` | 2 |  |
| `rich.live.Live` | 1 |  |
| `rich.markdown.BlockQuote` | 5 |  |
| `rich.markdown.CodeBlock` | 5 |  |
| `rich.markdown.Heading` | 5 |  |
| `rich.markdown.HorizontalRule` | 5 |  |
| `rich.markdown.ImageItem` | 4 |  |
| `rich.markdown.Link` | 7 |  |
| `rich.markdown.ListElement` | 4 |  |
| `rich.markdown.ListItem` | 6 |  |
| `rich.markdown.Markdown` | 1 |  |
| `rich.markdown.Paragraph` | 5 |  |
| `rich.markdown.TableBodyElement` | 6 |  |
| `rich.markdown.TableDataElement` | 5 |  |
| `rich.markdown.TableElement` | 5 |  |
| `rich.markdown.TableHeaderElement` | 6 |  |
| `rich.markdown.TableRowElement` | 6 |  |
| `rich.markdown.TextElement` | 4 |  |
| `rich.markdown.UnknownElement` | 7 |  |
| `rich.padding.Padding` | 1 |  |
| `rich.panel.Panel` | 1 |  |
| `rich.pretty.Pretty` | 1 |  |
| `rich.progress.BarColumn` | 3 |  |
| `rich.progress.DownloadColumn` | 3 |  |
| `rich.progress.FileSizeColumn` | 4 |  |
| `rich.progress.MofNCompleteColumn` | 3 |  |
| `rich.progress.Progress` | 1 |  |
| `rich.progress.RenderableColumn` | 3 |  |
| `rich.progress.SpinnerColumn` | 3 |  |
| `rich.progress.TaskProgressColumn` | 3 |  |
| `rich.progress.TextColumn` | 3 |  |
| `rich.progress.TimeElapsedColumn` | 4 |  |
| `rich.progress.TimeRemainingColumn` | 2 |  |
| `rich.progress.TotalFileSizeColumn` | 4 |  |
| `rich.progress.TransferSpeedColumn` | 4 |  |
| `rich.progress_bar.ProgressBar` | 1 |  |
| `rich.prompt.Confirm` | 10 |  |
| `rich.prompt.FloatPrompt` | 13 |  |
| `rich.prompt.IntPrompt` | 13 |  |
| `rich.prompt.Prompt` | 14 |  |
| `rich.rule.Rule` | 1 |  |
| `rich.status.Status` | 1 |  |
| `rich.syntax.Syntax` | 1 |  |
| `rich.table.Table` | 1 |  |
| `rich.text.Text` | 1 |  |
| `rich.traceback.PathHighlighter` | 3 |  |
| `rich.tree.Tree` | 1 |  |
