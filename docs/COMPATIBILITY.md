# Interface mapping

The source contract is Textualize Rich 15.1.0 at the revision in UPSTREAM. Keep the Python spelling of every public module, type, field and operation.

Blood 0.0.26 uses dotted namespaces, companion functions and explicit borrowing. Use `rich.color.Color.parse("red")` and `rich.text.Text.new("hi")`. Computed Python properties such as `ColorTriplet.hex` are methods. Reserved names use the raw identifier syntax, such as `Control.r#move`. Python exceptions map to typed failures. Blood supports trailing defaults and labeled fields on an options struct. For example, use `Console.new(width: 28, highlight: false)`. Optional values use `.Some(value)` or `.None`. A Python variadic sequence maps to a Blood vector. For mixed arguments, pass a tuple of two to four objects to `Console.print`, for example `console.print(("count",12i64),sep: "=")?`. To display a tuple as one value, wrap it in `rich.pretty.Pretty.new`. Module objects requiring runtime construction, including box presets, use zero-argument functions. Span offsets count Unicode code points.

## Record constructors

Use `.new(...)` for Rich records, including named tuples and dataclasses. For example, `rich.region.Region.new(2,3,40,10)` creates a region and `rich.segment.Segment.new("ok",.Some(style))` preserves a resolved style. A segment with `control: .Some([])` has an explicit empty control list. A missing control list is `.None`. Similarly, `Node.new(empty: "[]",children: .Some([]))` emits the empty container, while omitting the children leaves the node blank.

`Task.new` takes a typed clock function in the fifth position. Blood uses exclusive mutation for task state and has no Python reentrant lock parameter. `Column.new` accepts `ColumnOptions` and `Table.add_column` accepts `AddColumnOptions`. The option records have different field orders and highlight defaults. Both accept the same labeled arguments for styled headings and footers. Blood binds labeled options after the positional header, so supply an empty header when using only a styled heading, as in `Column.new("",styled_header: .Some(heading))`.

## Outstanding differences

The checklist tracks unfinished behavior. The inventory is a source reference, not a compatibility claim. Numeric values are bounded by Blood field types. Pure width helpers use the latest table for auto. The environment-aware `rich._unicode_data.load()` reads UNICODE_VERSION. Numeric versions select the nearest supported version at or below the request, bounded by the oldest table. Complete exception parity and platform-specific behavior require review.

The pure `cached_cell_len` and `cell_len` functions share immutable Unicode tables and fast paths for common single-cell ranges. Each measurement caches the last two width intervals it looked up. They have no persistent least-recently-used cache because mutable shared storage would add a service requirement to every caller. `get_character_cell_size` fails with `InvalidCharacter` for input other than one scalar. `chop_cells` fails with `InvalidCellWidth` for the zero-step slice that raises a Python ValueError. Propagate these failures with `?`.

Blood reserves the method names `copy` and `clone`, including escaped spellings. The four affected methods have these equivalents.

| Rich operation | Blood operation | Result |
|---|---|---|
| `Text.copy()` | `text.duplicate()` | Independent text and spans with length recomputed from the plain string |
| `ConsoleOptions.copy()` | `options.clone()` | Independent settings |
| `Column.copy()` | `column.duplicate()` | Column configuration without cells |
| `Style.copy()` | `style.duplicate()` | Equivalent style with an independent hyperlink identity |

Blood rejects a string default for a generic renderable parameter. Use `Live.empty()?` to defer the first paint until an update. Pass `""` to `Live.new` for an explicit blank frame or to `RenderableColumn.new` for an empty column. `Traceback.new` requires an explicit trace because Blood has no implicit active Python exception. The `frames` option on console logging supplies source locations and local values that Python obtains by inspecting its call stack.

Use a vector for multiple positional print objects of the same type. Blood generic constraints require a common element type. The scoped `rich.ConfiguredConsole` provider preserves settings and captured output across calls to the module-level functions. Function callbacks stay local to a console because Blood shared state requires portable data.

[Name coverage](reference/REVIEW.md) and [parameter coverage](reference/SIGNATURES.md) flag remaining differences. These reports cannot establish runtime equivalence.

## Runtime integrations under review

- Blood runs without the Python interpreter. For interactive hosts, provide `rich._extension.Interactive`, call `rich.pretty.install()` and `rich.traceback.install()`, and obtain a shell through `rich._extension.InstalledHooks.current()`. The host passes results to `displayhook` and structured traces to `excepthook`. These handlers do not change CPython's global hooks.
- A traceback takes explicit frame data. Pass absolute paths for file frames so suppression prefixes match. The extractor has no implicit import working directory and preserves relative paths. Python frame inspection and exception-chain discovery have no direct equivalent in this runtime.
- Use `Console.input` for a string prompt and `Console.input_text` for a styled `Text` prompt. Blood requires a concrete type for the default empty string. Both forms accept the same input options. Prompt streams take input text. Supply `rich.console.BufferedInput` together with the standard input and TTY services. Keep the same layer around consecutive calls so unread input stays available. Each scope supports one standard input reader at a time. Hidden prompts require a TTY.
- The JSON encoder accepts Blood values implementing `std.Json`. Use `.None` for compact output and `.Some(n)` for an indentation width. Text input accepts the extended numbers NaN, Infinity and -Infinity unless `allow_nan` is false. Values passed to `from_data` are encoded by `std.Json`, which serializes non-finite floats as null. For objects with custom conversion, non-string dictionary keys or references to other containers, use `JSON.from_graph`. The `std.Json` encoder has already resolved these details before `from_data` sees the encoded value.
- On Windows, `Console.from_environment()` uses terminal hints and a TTY check to select truecolor, 256 colors or plain legacy output. Plain legacy output disables automatic live refresh and cursor commands. With the optional Win32 provider, `rich._windows_renderer.windows_render` checks the destination handle and dispatches rendered segments to the appropriate backend. Ordinary `Console.print` does not load the optional provider. The [native Windows check](DEVELOPMENT.md#windows-console-adapter) runs in an isolated console.

## HTML and SVG templates

Pass a template to `export_html` or `export_svg` to choose the output fields. Omit it for the standard document. An empty template produces an empty string. Escape literal braces with `{{` and `}}`. Both exporters support named fields, string indexing, Unicode fill, alignment, string truncation and the `!s`, `!r` and `!a` conversions. Numeric fields support signs, grouping, integer bases, fixed, scientific, general and percent formats. A format specification can contain another field, as in `{width:{terminal_x}d}`. Attribute traversal on arbitrary Python objects is unavailable. The formatter limits widths and precision to 67,108,864 and the added output to 64 MiB per template. Existing recorded text does not count toward this expansion limit.

Use `Console.new(record: true)` for recording. Text and HTML export and save operations raise `rich.errors.ConsoleError` with the upstream assertion message when recording is disabled. SVG export accepts an empty recording. Use `console.export_text(styles: true)?` to include ANSI styles and terminal controls. Plain text excludes controls. Nested capture scopes consume the shared buffer when each capture ends.

Use `?` to propagate the export failures. Unknown names raise `NotFound` and malformed templates raise `std.Malformed`. If formatting fails, HTML preserves the recorded output. SVG clears the recording before formatting when `clear` is true, as Rich does. The save methods also propagate filesystem errors.

## Protocol and type mappings

Python aliases such as `StyleType`, `RenderableType`, `TextType` and `PaddingDimensions` describe unions. Blood has no transparent type aliases. The native API accepts concrete values, generics or tagged variants according to the operation. Fixed sets of strings such as `AlignMethod` use refinements. Callback types are written as function types. Generic variables such as `T`, `DefaultType` and `ProgressType` are declared on their functions and structures. The `copy` restriction also applies to `ConsoleOptions`, `Style` and `Column`.

Use `rich.bar.Bar.new(10.0,1.0,8.0,color: "red")?` to construct a block bar. Invalid color names raise `rich.color.ColorParseError` during construction. Blood requires fixed types for arguments with defaults, so pass existing Color objects with `resolved_color: .Some(fg)` or `resolved_bgcolor: .Some(bg)`. The bar stores both colors in `style`. A mixed table row accepts `.BlockBar(bar)`. Nonfinite block positions and pulse offsets fail with `NotRenderableError` carrying Python’s conversion message. `ProgressBar.new()` preserves Rich’s integer spelling of the omitted count in its representation. Passing or updating with `0.0` preserves the decimal point. Blood uses a reserved NaN payload (`0x7ff8000000000001`) to detect omission in the constructor.

For styled column headings and footers, pass `styled_header` and `styled_footer` to `Table.add_column` or `Column.new`. Use `Table.from_columns` for a vector of configured columns and `Column.from_text` for a styled heading. Use `styled_title` and `styled_caption` for literal table labels. These options keep the string and empty-vector defaults on the regular constructors, which Blood cannot infer for generic arguments.

Use `resolved_style: .Some(style)` on a table, column or row for an existing Style object. Header, footer, border, title and caption options accept the same `resolved_` prefix. A resolved style takes precedence over its named counterpart. Rich looks up the empty theme key for a null table, border, table header, table footer or body column style. The optional name in `Row.style` distinguishes an omitted style from an explicit empty name. Use `resolved_row_styles: [.Some(style), .Name("warning")]` to alternate a Style with a theme name. A nonempty resolved sequence replaces `row_styles`.

`Table.get_row_style(console, index)?` resolves the alternating style first and overlays the row’s explicit style. Blood uses a signed index for negative offsets and reports `NotFound` for an out-of-range row and `rich.errors.MissingStyle` for an unknown style.

Tree labels, columns and table cells accept nested Group, Styled, Align, VerticalCenter, Padding, Constrain, Screen, LiveRender and Panel values when their contents implement `CellContent`. Pretty values preserve their formatting options in a cell. For mixed table rows, pass a `Vec<rich.table.Cell>` with variants such as `.Raw("key")`, `.Text(value)`, `panel.as_cell()` and `.Grid(inner_table)`. Uniform rows accept a slice of the underlying type. The console evaluates these cells at the available width. The typed `RichCast<R>` protocol expresses a conversion to a statically known type. Use the render protocol derive for chains of these conversions.

[Internal module coverage](reference/INTERNAL.md) lists implementation modules separately. The generated Unicode tables are packed into lookup functions, one per version and data kind. The `windll` objects used by ctypes are replaced by an optional Blood service.

## Input, tracking and exception data

Construct prompts with `Prompt.new("Name")?` or call `Prompt.ask("Name")?` directly. Use `new_text` and `ask_text` for styled Text arguments. Invalid markup fails when the prompt is created. Blood 0.0.26 cannot raise or catch generic errors. `InvalidResponse.new(message)` returns the catchable `InvalidResponse` for strings and a `StyledResponse` for Text. Both preserve the message through `__rich__` and `on_validate_error`. The retry loop catches only `InvalidResponse`. To supply a stream without a default, use `Prompt.ask("",stream: .Some(input))` or `p.__call__(.None, .Some(input))`. A typed default must match the result type. The `pre_prompt` trait supplies the default hook. Blood does not dynamically dispatch Python subclass overrides.

For `PromptBase`, `Prompt`, `IntPrompt` and `FloatPrompt`, omit `choices` or use `.None` for unrestricted input. Supply a list with `choices: .Some(["Red","Blue"])`. Blood needs an option to distinguish absence from `.Some([])`, which rejects every entered value. Calling `check_choice(value)?` without a list raises `rich.errors.AssertionError`. `Confirm` has a built-in list and accepts a plain vector such as `choices: ["yes","no"]`. Case-insensitive comparisons use Unicode lowercase and return the first matching choice in its original spelling for string prompts.

A supplied string stream retains line endings. End of input selects a supplied default. When the supplied stream is exhausted after invalid input and no usable response is possible, validation can return `EndOfInput`. Password entry uses the TTY.

For `rich.filesize.decimal(1111i64,precision: 2)?` and `pick_unit_and_suffix`, specify the numeric type of literals so Blood can infer the generic argument. Both accept `i64`, `u64`, `std.bigint.BigInt` and `f64`. Precision uses `i64` and the separator uses `str`. Pass `"None"` for the literal separator Python produces from `None`. Negative precision raises `rich.filesize.ValueError` when formatting scaled units. An empty suffix list raises `rich.filesize.UnboundLocalError`. The returned unit uses `i64` and raises `std.Overflow` if it exceeds that range.

`TextColumn` and `TaskProgressColumn` format task attributes and `{task.fields[name]}` before parsing markup. Replacement text stays literal even if it contains braces. For example, `{task.completed:.1f}/{task.total:g}` preserves fractional progress. Task amounts use Blood floats. Custom fields are strings, so numeric format codes apply only to numeric task attributes. Invalid formats and missing fields propagate as `MarkupError` through the column rendering API.

For a resolved Style, pass `.Some(style)` as the final `resolved_style` argument to `TextColumn.new` or `TaskProgressColumn.new`. The module helpers `track`, `open` and `wrap_file` accept the same four resolved bar style options as `BarColumn`.

`Progress.track` returns an owning iterator. Blood cannot hold an exclusive borrow of the original progress display between iterations. Inspect the current tasks on `cursor.progress`. An existing task ID is checked when the iterator is created because `std.Iter.next` cannot report a missing ID. The first iteration creates or updates the task. Use `cursor.next_with_refresh()?` for display updates or `cursor.next()` for state only. Automatic tracking publishes counts at iteration boundaries after the update period and flushes the final count on exhaustion. Manual tracking advances after each yielded item. Call `cursor.close()?` on early exit or after finishing a displayed sequence with state-only iteration. The iterator stops only a display it started.

Progress columns expose `get_table_column`, `render` and a mutable `__call__` that caches results by task. `add_task`, `advance`, `reset` and tracked reads can refresh a running display, so they require the standard output service and propagate rendering errors. `Progress.tick()` rebuilds the frame when the refresh interval has elapsed. Resetting a task refreshes the display even in manual mode. Use `.Renderable` with a tagged table cell for a column in a mixed table.

`RichHandler` consumes a native `LogRecord`. Use `setFormatter` with `rich.logging.Formatter` for percent, brace or dollar placeholders. Use `setLevel` for the threshold and `addFilter` for named logger filters. The calling logger applies the threshold. A record highlighter can inherit, disable or replace the handler highlighter. `RichHandler.render` accepts a `rich.table.CellContent` message so nested panels and tracebacks can use the final column width. It requires `std.sys.Clock` for conversion from a record’s timestamp to local time. For a callable time format, set `handler.time_formatter` to `.Some(callback)` where the callback takes `std.time.DateTime` and returns `rich.text.Text`. Blood keeps this callback separate from the string argument `log_time_format`. A formatter’s nonempty `datefmt` takes precedence over both. For a styled `Text` level, use `LogRender.call_with_level(console, items, level)`. Blood cannot use the default string argument for a generic level type, so `LogRender.__call__` accepts a string with optional markup. Supply exception data in `record.traceback`. Plain formatting uses the supplied frames and notes. Rich tracebacks use the handler layout options. Python runtime frame discovery, arbitrary formatter subclasses and Python's full formatting grammar are outside this adapter.

`Progress.open` and `wrap_file` return an owning reader. Inspect the task on `reader.progress`. The module-level `rich.progress.open` and `rich.progress.wrap_file` helpers manage a byte-count display on context entry and exit. Instance methods leave the display under the caller’s control. Pass a byte vector to `wrap_file`. Byte reads, line reads and seeks update the byte position. Call `reader.__next__()?` for each binary line until it returns `.None`. Reading can fail and requires the filesystem and output services, which Blood’s `std.Iter.next` cannot request.

Use `read_text()?` to decode the remaining bytes. Blood requires a fixed return type for `read`, so it returns bytes in every mode. As in the pinned implementation, `r` and `rt` select text decoding options while `rb`, `br` and `tr` select binary reads. The reader, `Syntax.from_path` and `Theme.read` share support for UTF-8, UTF-8 with a signature, UTF-16, UTF-32, ASCII, Latin-1 and Windows-1252. Use an explicit `-le` or `-be` suffix for UTF-16 and UTF-32 files without a byte order mark. This reader reopens its path for positional reads, so replacing a file during a read can change the source. It does not implement the full Python codec registry or text stream buffering.

`Console.print_exception` needs a structured traceback as its first argument. Pass a string or a `rich.traceback.ExceptionValue` as the second argument of `Traceback.extract` and `Traceback.from_exception`. The third argument supplies the outer traceback. Nested exceptions carry their own frames in `traceback`, and may have notes, syntax error details, a boxed cause or context, and a vector of grouped exceptions. Local variables are explicit pretty-print nodes. The extractor honors the `_rich_traceback_omit` and `_rich_traceback_guard` frame locals before filtering displayed variables. The theme is selected by name. Token colors may differ where the Blood and Python lexers disagree.

## Live output and context managers

`Live.new` accepts a typed `get_renderable` callback. `Live.update` checks the refresh interval, and a caller running an event loop can call `Live.tick()` while idle. Send standard output or error through `Live.write` to apply the configured stream redirection. Each stream buffers partial lines and tracks ANSI styles independently. Stopping the outer display flushes any remaining text. Ordinary `live.console.print` calls replay the displayed frame even when redirection is disabled. They leave pending updates for the next refresh. Native process-wide output streams are unchanged. Nested displays share the outer overflow policy. A child that emits no trailing newline shares its last row with the next display. Use `console.render(live_render)` for segments including control codes. The mutable `live_render.render(console)` helper returns styled text and updates cursor height.

For automatic redraws during idle work, call `Live.background()` or `Status.background()` instead of entering the display. Blood requires a dedicated thread handle to be consumed exactly once. A cloneable `Live` cannot own that handle, so a linear `rich.live.Background` session owns the worker and serializes its terminal output. Use a native build with `std.sys.Threads` and a stateless `std.sys.Stdio` provider.

```blood
let status = console.status("Working")?
let session = status.background()?
let refreshed = session.wait_for_refresh(1000000000)
let restored = rich.live.Background.stop(move session)?
```

Always join with `Background.stop`, including on error paths. It returns the updated console, including captures, or reports a worker error. `update`, `write` and `refresh` report whether the queue accepted the request. A successful send may precede the actual redraw. `wait_for_refresh(timeout_ns)` consumes a notification. Multiple notifications can coalesce.

The worker receives a snapshot of the console, with a prepared sequence of frames for spinners and statuses. Other values render once on the caller's thread and retain that frame until the next update. An already running display, nested live stack, render hooks, custom console callbacks and a live provider cannot transfer to the worker. Use cooperative refresh with those features. The worker refreshes automatically only on an interactive terminal.

For nested displays, start the inner display with `console: outer.console.clone()`. When the inner display stops, assign `outer.console = inner.console.clone()` before resuming the outer one. Blood consoles own their recording, cursor state and display stack. Passing the updated snapshot back lets the outer display clear the full height of the previous frame. The outer display controls overflow for the group. Alternate screens crop and pad the frame to the terminal size.

Context exit methods accept optional exception type and value strings and an optional structured trace. Blood callers can omit them on success. `rich.reconfigure` accepts the same labeled settings as `Console.new`. To retain an already constructed console and its captures in a `ConfiguredConsole` scope, use `rich.ConsoleConfiguration.replace(console)`.

## Notebook rendering

Rich renderables that inherit the notebook protocol expose `_repr_mimebundle_()` directly. Provide `rich.ConfiguredConsole` for shared width and theme settings. The `include` and `exclude` vectors filter MIME types. Supply optional notebook metadata in `kwargs` as a map of JSON values. Rich ignores these extra entries. A live display requires a renderable snapshot from `get_renderable()`.

`rich.jupyter.print` takes the same print options as the console and uses the configured console. For a notebook, provide a `rich.jupyter.Display` implementation with a `publish` method and configure `force_jupyter: true`. The default display discards bundles when no notebook host is present. `Console.print_jupyter` exposes the host-aware path explicitly. Regular `Console.print` writes to the selected Blood stream. The integration test compares a narrow configured console with Rich and publishes both representations through a local IPython kernel.


## JSON object graphs

A `rich.json.DataGraph` holds an indexed collection of nodes. Use `.Value` for standard JSON, `.Array` for child indices, `.Object` for pairs of key and value indices, and `.Custom` for a named object with a JSON payload. The graph defaults to node zero. The `r#default` callback converts custom objects to `std.json.Value`. An unsupported key fails unless `skip_keys` is set. A cycle fails at the back edge with `check_circular` enabled. Disabling that check retains the runtime nesting limit. Shared subtrees are allowed.

The standard `JSON.new`, `JSON.from_data` and print paths accept the same options. As with a decoded Python dictionary of ordinary string keys and JSON values, these inputs never require a custom fallback or cycle detection. Blood cannot specialize a generic implementation for an arbitrary type implementing `std.Json` alongside a separate graph implementation, so the graph method is explicit.

## Text mutation and internal utilities

`AnsiDecoder.style` is a resolved `Style`. Reuse one decoder across calls to preserve color attributes and OSC 8 hyperlinks. The decoded spans retain literal terminal styles when the console theme changes. Read the SGR definitions with `rich.ansi.SGR_STYLE_MAP()`. Use a homogeneous vector of string or resolved style pairs for `Text.append_tokens`. An empty string or `Style.null()` represents an unstyled token.

Use `text.render(console)?` for direct segments and `console.render(text)?` for layout. Direct rendering without spans returns a single unstyled segment, even for empty text. Console layout applies the base style and line ending. The `styled` field distinguishes an explicit empty style from an absent style. Direct rendering reports reversed spans as `InvalidSpan` and gaps outside the text with no active style as `UnstyledInterval`. Console rendering maps these to its shared `NotRenderableError`.

Use `text.with_indent_guides()?`. An explicit zero indentation size raises a checked `rich.text.ZeroDivisionError` when a nonblank line requires division. The Pretty and Syntax renderers report this through their shared `NotRenderableError`. Negative indentation sizes leave nonblank lines unindented by guides. A span that exceeds the available range during tab expansion or line splitting raises `NotFound` before guide insertion.

`Text.stylize`, `Text.stylize_before` and `Text.highlight_words` accept either a string or a `rich.style.Style`. For an object, the span stores the style definition and its metadata separately. The resolved style at a character includes both.

`Text.append` and `Text.__add__` accept strings or styled text. Use `text.append("word","red")?` for a styled string or `text.append(other)?` for an existing `Text`. A separate style on a nonempty `Text`, even an empty style string, raises `rich.text.TextValueError`. Blood requires one failure signature across generic implementations, so both forms use `?`. The string parameter reserves a single NUL for an omitted style.

`Text.assemble` accepts vectors of strings, text objects, or pairs of text and either a style name or a resolved `Style`. Blood requires one element type per vector. Use `rich.text.Part` to mix these forms in one call. For example, the following preserves the nested spans and the link identity of an existing `action` style.

```blood
let parts: Vec<rich.text.Part> = [
    .Plain("Open "),
    .Rich(label),
    .Styled(" in ", "dim"),
    .Resolved("browser", action),
]
let message = rich.text.Text.assemble(parts)?
```

`Text.new`, `Text.from_markup`, `Text.from_ansi`, `Text.assemble`, `markup.render`, `Text.append`, `Text.styled` and `Text.with_indent_guides` keep the optional string argument in its original position. Blood cannot infer a generic style type when the argument is omitted. These methods therefore accept a trailing `resolved_style: Option<rich.style.Style>`. Pass `.Some(layer)` to use a style object in place of the string. This preserves the style’s metadata and link identity, including on blank guide lines. `.Some(Style.null())` explicitly disables styling. `Console.new`, `Console.render_str`, `Console.print` and `Console.out` accept the same input as a labeled option. The constructor setting also works through `rich.reconfigure`. When both options are supplied, `resolved_style` takes precedence over the name.

`Console.out` uses the same checked errors as `Console.print`. It joins the string arguments before printing and disables markup, emoji substitution, wrapping and cropping. A per-call style applies to text inserted by a render hook and to custom endings, while line breaks stay unstyled. A console-wide style applies before hooks. A style on the content takes precedence over either default.

A constructed `Text` stores a supplied object in `resolved_style` and leaves `style` empty. Assigning a nonempty name to `style` takes precedence. To clear the base entirely, set `style = ""` and `resolved_style = .None`. Copies retain the original link ID. Rendering through the console combines the base with the line’s spans and assigns the resulting link a fresh ID.

```blood
let action = rich.style.Style.new(bold: .Some(true),link: "https://example.com")
let label = rich.text.Text.styled("run","","","",.Some(action.clone()))
let _ = label.append(" task","",.Some(action.clone()))?
let guided = label.with_indent_guides(.Some(2),"│","",.Some(action))?
```

When a crop leaves a negative stored length, Rich raises `ValueError` wherever an edit calls Python’s `len()`. Blood reports `rich.text.TextValueError` with the same message. Appending a nonempty string in this state adds the sanitized characters before raising the error. The stored length stays negative. A join validates its separator only between items and only if the separator has visible text. When collecting print arguments, the console maps the same failure to `rich.errors.NotRenderableError` because the render protocol has a fixed error set. The console parses markup in each consecutive run of strings and text before checking lengths. A control or panel ends the run. Collection finishes before panels render. Direct rendering and rendering a child of `Group` skip this collection step.

Use signed counts for `pad`, `pad_left`, `pad_right`, `right_crop`, `set_length`, `rstrip_end` and `extend_style`. The three padding methods raise a checked `rich.cells.InvalidCharacter` error unless the padding string contains one Unicode scalar. The `align` method validates the character only when the width after truncation differs from the requested width.

The widths passed to `rich.cells.set_cell_size`, `Text.truncate` and `Text.align` are signed. At zero width, Rich’s ellipsis mode passes −1 to the cell sizing function. For ordinary single-cell letters this keeps all but the last character before adding the ellipsis.

`Text.right_crop` follows Rich’s stored length even when it differs from the number of visible characters. For example, after `Text.new("abc")` and `right_crop(0)`, `plain` is empty and `__len__()` returns 3. The native `len()` helper counts the Unicode scalars in `plain`. Use `set_plain` when replacing the content so the stored length and spans follow Rich’s property setter.

Use `text.__getitem__(1i64)?` for one character or `text.__getitem__(rich.text.Slice { stop: .Some(5) })?` for a slice. Blood requires the integer type on literals passed to a generic parameter. Omitted bounds and negative offsets follow Python. Use signed scalar offsets (`Vec<i64>`) for `text.divide(cuts)?`. Each adjacent pair defines an independent slice, including descending and negative cuts. `text.fit(width)?` accepts a signed character count. When Rich raises `IndexError` for a span beyond the available lines, slicing, `divide`, `split`, `fit`, `wrap` and `expand_tabs` report `NotFound`. With no cuts or no matching separator, Rich returns a copy and recalculates its length from the visible text. A zero step raises `ZeroSliceStep`, another unsupported step raises `InvalidSlice`, and an out-of-range integer raises `NotFound`. An empty separator in `Text.split` raises `EmptySeparator`.

Use `text.expand_tabs()?` to use the text’s tab size, defaulting to eight. The scalar arguments to `Text.new` and `expand_tabs` reserve `std.i64.MAX` for omission. The stored `Text.tab_size` field uses `Option<i64>` so a copy preserves `.None` and `.Some(0)` separately. Both `expand_tabs` and `wrap` take signed tab sizes. Zero raises `ZeroDivisionError` only if the text contains a tab. Negative sizes replace each tab with one space. Console rendering maps partition failures to `NotRenderableError` within the render protocol’s fixed failure set.

For `rich.containers.Lines`, use `rows.__getitem__(-1i64)?` to select the last `Text` or `rows.__getitem__(rich.text.Slice { step: -1 })?` to get a reversed `Vec<rich.text.Text>`. Line slices accept any nonzero signed step. A zero step raises `rich.text.ZeroSliceStep`. Selected values are owned copies. Use `rows.__setitem__(1i64, value)?` to replace a line and borrow the updated collection. Slice assignment takes a vector of text values. A unit step allows insertion, deletion and resizing. Other steps require the same number of replacements as selected rows or raise `rich.containers.SliceSizeMismatch` before changing any rows. Blood uses a single failure set for each generic method, so integer calls also declare the slice failures.

`Text.append`, `append_text`, `append_tokens` and `on` return a borrowed view of the updated text. Use `set_plain` for Rich's property setter behavior, including control stripping and span trimming. A direct assignment to the public field cannot invoke a setter in Blood.

The loop helpers accept vectors and return vectors of flagged values. `pick_bool` raises a typed `EmptySelection` failure for an empty vector. File adapters implement `FileLike.try_fileno`, which lets `get_fileno` map a failing operation to an absent value. The native timer uses monotonic elapsed time.

## State and ownership

Blood owns values stored inside other values. A `Console.capture()` object therefore owns a console. Call `capture.__enter__()`, write to `capture.console`, then call `capture.__exit__()` and `capture.get()`. To operate on the original console and guarantee cleanup when the operation fails, use a scoped block.

```blood
let output = console.capture_with({ mut target: rich.console.Console =>
    target.print("[bold]Ready[/]")?
})?
```

`console.with_theme(theme, body)` likewise runs the block on the original console. An explicit `begin_capture()` and `end_capture()` pair also uses that console. A call to `rich.get_console()` returns a snapshot. Use the `ConfiguredConsole` provider for persistent module-level operations.

`layout.get(name)` and `layout.__getitem__(name)` return snapshots. Blood’s returned views are read-only. Use `layout.update_named(name, value)` to replace a node’s content or `layout.with_named` to edit the node itself. Both return false when the name is absent. A callback can propagate failures with `?`.

```blood
let layout = rich.layout.Layout.new()
layout.split_row([rich.layout.Layout.new("side"), rich.layout.Layout.new("", name: "body")])
let found = layout.with_named("body", { mut body: rich.layout.Layout =>
    body.split(["top", "bottom"])?
})?
```

The split methods accept slices of layouts, strings or other values implementing `rich.table.CellContent`. Use a vector of `rich.table.Cell` for mixed types. A missing or empty constructor label produces a size placeholder. Use `layout.update("")` to clear the area. Use `Layout.from_renderable(value)` for typed content. `Layout.render` returns a map for the supplied dimensions. Use `layout.children()` to inspect visible children and `layout.with_child(index, body)` to edit a visible child by position. Named lookups also find hidden nodes.

Blood borrows the layout during rendering. Printing a layout or passing it to `console.update_screen` saves its frame on the console. Nested layouts keep the dimensions supplied by their parent. Their refresh coordinates start at the layout’s own origin, as in Rich. Use `layout.displayed_map(console)` to inspect it. The first `layout.refresh_screen(mut console, name)` transfers the frame to `layout.map`. Refresh uses the displayed rectangle even if a child has since been hidden or split. A replacement node with the same name has no displayed rectangle and raises `NotFound`.

The console retains up to 16 distinct pending roots to bound memory use. The cache includes layouts inside panels, tables, trees, groups, screens, live displays, columns and alignment wrappers. Measurement and the read-only `console.render(layout)` leave the cache unchanged. To retain a frame explicitly, assign `layout.map = layout.render(console, options)?` using the displayed dimensions.

`Tree.new` and `Tree.add` take strings or values implementing `rich.table.CellContent`. Blood requires a common type for replaceable labels and mixed columns, so `Tree.label` and each item in `Columns.renderables` use `rich.table.Cell`. Assign `tree.label = .Raw("new")` or `columns.renderables[0] = .Text(text)`. Other renderables can supply `value.as_cell()`. `Tree.add` returns the child index for use with `tree.children[index]`. Use `tree.add("branch", style: .Some("on blue"))` for an explicit child style. Use `resolved_style: .Some(style)` and `resolved_guide_style: .Some(guide)` for Style values on either method. Each omitted style inherits its parent field at insertion. A child name replaces the corresponding stored Style value. An explicit empty string keeps the field empty. Pass `highlight: .None` to inherit the parent’s setting. Rich uses the root’s highlighting policy to render the entire tree.

`Columns.new` accepts strings. For typed items, including nested Columns, use `Columns.from_renderables` or `add_renderable`. Column widths, minimum and maximum widths, and table and column padding accept signed integers. Rich distributes space using signed widths before constraining the width available to each cell. The typed constructors let Blood infer a concrete element type even when the ordinary constructor has an empty default. Pass `styled_title: .Some(text)` for a literal `Text` title because the `title` field takes a markup string. An empty `align` string corresponds to Python’s `None`. Explicit alignment positions the entire item, including multiline text. The render protocol has a fixed set of failure types, so an invalid alignment raises `rich.errors.NotRenderableError` with Rich’s error message.

`Progress.get_renderable()` returns a group of tables. Task updates, start, stop and refresh that perform terminal writes require a standard I/O provider and propagate failures with `?`. Progress refresh is cooperative. The elapsed interval is evaluated on updates, task advances, tracked reads and explicit calls to `Progress.tick()`.

## Traceback input

For contextual rendering, split the source at each newline and preserve any final empty part in `Frame.source`. Supply `last_instruction` as a pair of (line, column) positions for error underlining. Columns begin at zero. A synthetic filename such as `<stdin>` shows the function and any supplied locals without a source panel. To include a known syntax error file in the panel header, set `_SyntaxError.source_available` to true. Line numbers start at one. If the file is unavailable, provide the current statement as `Frame.line`. The formatter uses the configured context radius, theme, code width and wrapping policy. It never opens an arbitrary path while rendering.

## Rendering overrides

`ConsoleOptions.no_wrap`, `Text.no_wrap`, the last argument of `Text.wrap` and the `safe_box` arguments of panel and table constructors take optional booleans. Use `.None` to inherit and `.Some(false)` to override an enabled default. Top-level `Console.print` collects inline arguments into a new text object, so its tab size and wrapping settings come from the print context. `Console.render` and text nested in a `Group` keep the text’s own settings. During rendering, `Text.tab_size` inherits the console setting only when it is `.None`. Rich renders an effective tab size of zero using eight columns. Direct expansion with an explicit zero and a tab raises `ZeroDivisionError`.

`Box.new` and `Box.get_row` fail with `rich.box.InvalidBox` for invalid border data and level names. Handle those calls with `?`. The generated built-in boxes retain their identity for platform substitutions. Custom boxes preserve their original line endings.

The ISO 8601 highlighter uses a lookahead to enforce consistent separators because Blood's regex engine rejects Python's named conditional groups. The differential cases check every capture name and offset for compact and separated timestamps and reject mixed forms.

## Style lookup and errors

`Markdown.new("x",style: "on red")` resolves the style through the console theme. For a typed Style, use `resolved_style: .Some(style)` to keep the string default for `style`. Paragraph and heading padding stays outside the content style.

`Emoji.new("warning",variant: "emoji",resolved_style: .Some(style))?` takes an existing Style. The positional `style` argument keeps the string default `"none"` because Blood requires a single concrete type for that default. Unknown names raise `NoEmoji` with the original name and Rich’s quoted error message.

`Theme.styles` and `DEFAULT_STYLES()` map names to `Style` values. `ThemeStack.get(name, r#default: .None)` returns an optional style. Pass string definitions to `Theme.new` or a map of constructed styles to `Theme.from_styles`. The latter keeps metadata and custom color values. Separate constructors let Blood infer the map type when the argument is omitted. As in the pinned Rich version, entering a theme context always inherits the current theme. Use `push_theme(theme,false)` directly to hide previous entries.

Use `console.get_style(name)?` to resolve a theme entry or a literal style. Passing a `Style` preserves its hyperlink identity. Resolving a string creates a fresh identity for a link. An unknown name raises `rich.errors.MissingStyle` unless you supply a fallback. Blood’s `StyleFallback` accepts `.Some(rich.style.Style.null())` for a typed style or `.Name("accent")` for a theme name or literal definition. `Text.get_style_at_offset` propagates a missing base style and ignores unknown inline styles. Use `?` with `Text.wrap` and `Lines.justify` because full justification looks up the styles on either side of a gap and can raise `MissingStyle`. A theme entry applies to the whole name. A custom name followed by a modifier is valid only if the complete name is registered or parses as a literal style.

Required renderer styles can raise `MissingStyle` during rendering or measurement. Inline text and markup spans permit unknown names. Printing checks markup in top-level strings before reporting a missing print style. Standalone child renderers run after this lookup.

`Color.parse` accepts Unicode decimal digits in RGB components. Indexed colors require one to three ASCII digits. Blood reports invalid integer components through `ColorParseError.message`. Python raises a built-in `ValueError` for this case. The difference also affects the exception type when an invalid integer occurs inside a style definition.

Use `Style.new(meta: .Some(fields))` to provide metadata. The option distinguishes an explicitly empty map from absent metadata. For a style containing named colors, use `rich.style.Style.parse("bold red on blue")?`. For separate color objects, use `Style.new(color: .Some(red),bgcolor: .Some(blue),bold: .Some(true))`. The typed color fields cannot accept strings interchangeably. `Style.pick_first()` with no candidates raises `NotFound`. A candidate list contains optional styles. Empty calls to `Style.combine([])` and `Style.chain()` map Python’s `StopIteration` to `NotFound`. Use `?` to propagate the failure. Popping the last entry from a `StyleStack` removes the entry and raises `StyleStackError` with Rich’s index error message. Reading the current style or pushing onto the empty stack also fails.

`Color.from_rgb` accepts integer and floating-point channels in the range 0 to 255. Blood needs type suffixes on literals passed to generic parameters, as in `Color.from_rgb(12u8,34i64,56.75f64)`. The result truncates the fractional channel to 56. Use `color.get_truecolor()?`, `color.downgrade(.STANDARD)?` and `color.get_ansi_codes()?` to propagate failures. An unavailable palette entry or a missing channel required by the color type raises `NotFound`. When rendering a malformed color record, infallible output helpers use the terminal default for the affected channel.

## Terminal settings

The `force_terminal`, `no_color` and `force_interactive` options take `Option<bool>` to distinguish a missing override from an explicit false. Use `.Some(false)` to override an environment setting. `Console.new` uses the supplied `_environ` map. Use `Console.from_environment()` with `std.sys.Stdio`, `std.sys.Env` and `std.sys.Tty` to read the host environment and measure the terminal. The console takes a snapshot at construction. After a resize, call `set_size` or construct a new console. `is_interactive()` also checks `TTY_INTERACTIVE`, independently of color support.

## Layout, palettes and pagers

The render protocol has a fixed set of failures. Invalid padding in `Panel`, `Columns`, `Table` and `Syntax` raises `rich.errors.NotRenderableError` with Rich’s message. Table and syntax constructors are infallible in Blood, so they report invalid padding at measurement or rendering time. Direct `Padding.unpack` and `Padding.new` calls report `InvalidPadding`. Its `message()` method returns Rich’s diagnostic. A fixed column width plus spacing that exceeds the available width, or totals zero, produces Rich’s division-by-zero message through `NotRenderableError`.

Use a vector of one, two or four signed dimensions for `Padding.new`. For example, Python's `Padding("x", 2)` is `rich.padding.Padding.new("x",[2])?`. The constructor keeps a concrete vector type because Blood rejects a concrete default value for a generic parameter. A single dimension applies to all four sides.

`Padding.unpack` accepts a scalar such as `3i64`, a pair such as `(1i64,2i64)`, a four-element tuple, a typed array or a vector. Use `[3i64]` for a one-element tuple. The signed suffix supplies the type for generic calls. `Padding.indent` also accepts signed levels. Negative sides affect the space available to the child. They add no visible spaces.

A vector of screen children is stacked vertically. A mixed collection can use a common renderable type or an explicit group. To apply a resolved background style to screen content and padding, pass it after the application mode, as in `rich.screen.Screen.new(children,"",false,.Some(layer))`.

Use `Align.new("x","left","",vertical: "middle")?` or `Align.left("x",vertical: "middle")?`. Blood requires the positional alignment and style before the constructor’s labeled options. For padding, pass `style` and `expand` by label after the dimensions. Alignment width and height take optional signed values. Omitting `vertical` disables vertical alignment. Passing an empty string raises `InvalidAlignment`, whose `message` identifies the invalid argument.

`Padding.new`, `Align.new` and its three alignment helpers accept `resolved_style: .Some(layer)` for a `Style` object. `VerticalCenter.new` accepts the same value as a third positional argument after the style name. These separate inputs preserve support for omitted style names in Blood. A resolved style takes precedence over the string and keeps metadata on padding. `VerticalCenter` styles the inserted blank rows only.

Handle `InvalidAlignment` from the alignment constructors, `EmptyPalette` from matching an empty palette and `InvalidRatio` from a zero denominator or a nonpositive distribution weight. The layout renderer clips negative region dimensions to zero before allocating display lines. Ratio arithmetic uses signed 64-bit integers.

The default system pager reads `MANPAGER` and then `PAGER` for an interactive stream. It accepts an executable and space-separated arguments without shell expansion. A redirected stream receives plain output by default. For a custom pager, pass `rich.pager.SystemPager { handler: .Some(show_page) }`, where `show_page` accepts the captured string. The context needs the environment, process and standard I/O services when exiting.

## Events, highlighters and animation

Markup handlers store the parsed handler and argument tuple as a string in the style metadata map. For example, `[@click=close('dialog')]x[/]` carries `('close', ('dialog',))` under `@click`. The native parser reads nested tuples, dictionaries, sets, quoted text and bytes, numbers including complex values, booleans, `None` and `...`. Named escapes use Unicode 16 character names and aliases. Parsing never invokes the named handler. Blood strings require valid Unicode scalars, so isolated surrogate escapes fail. Sets of integers and real numbers follow the pinned 64-bit CPython iteration order. For other sets, including strings whose Python hashes vary by process, the parser keeps insertion order. The tag grammar excludes a nested opening square bracket. Theme construction and reading report invalid styles through `StyleSyntaxError`.

Built-in highlighters accept strings or text. For a custom implementation, call `rich.highlighter.Highlighter.__call__(highlighter,input)?`. Blood 0.0.26 rejects a generic method body on this trait.

`Text.highlight_regex` accepts a pattern string or a compiled `regex.PcreMatcher`. String patterns use Python’s word character rules for Unicode letters, numbers and underscore. Whitespace includes the four ASCII information separators. A precompiled matcher retains Blood’s character classes. For a `Style` object use `Text.highlight_regex_style(pattern, style, style_prefix)`. For a callable style use `Text.highlight_regex_with(pattern, selector, style_prefix)`. Blood needs a separate method to distinguish a function from the optional string argument. The selector has type `fn(str) -> Option<rich.style.Style>`. Returning `.None` skips styling the whole match. Named captures still receive their prefixed styles. A string pattern can retry a consuming alternative after an empty match at the same position. A compiled matcher does not expose its pattern or offer that retry, so use a string for alternatives such as `^|a`.

`Status.new` and `Console.status` accept strings, styled text and other values implementing `CellContent`. For a spinner with a non-string label use `Spinner.from_renderable(name, label)`. To replace a non-string label, use `Status.update_renderable` or `Spinner.update_renderable`. These methods avoid an unbound generic type when the optional text argument is omitted. Status keeps the plain string in `status` for text labels and the styled label on the spinner.

Use `Spinner.new("dots","work",style: "red",speed: 2.0)?` and `spinner.update(text: "ready",speed: .Some(1.0))?` for Rich’s keyword-only options. Pass a resolved Style with `resolved_style: .Some(style)` or use `resolved_spinner_style` for status options. On `SpinnerColumn.new`, the trailing `styled_finished_text` accepts a literal Text object, including its spans. Blood needs a concrete type for the default markup string.

`Status.start()?` defers the first paint. Label, speed and style updates take effect on the next refresh. Replacing a running spinner refreshes it immediately.

`Live.new`, `Live.empty`, `Progress.new` and `Status.new` reject nonpositive refresh rates with `rich.errors.AssertionError`. Use `?` to propagate this checked failure. The module helpers `track`, `open` and `wrap_file` treat zero as the default rate and propagate negative-rate errors. Progress configures its live display at construction.

`LiveRender.new` accepts a style name in its second argument. Blood needs a concrete type for this defaulted argument, so pass a Style object with `resolved_style: .Some(style)`. Names, including the empty name, use the current console theme. A supplied Style bypasses theme lookup.

Live evaluates a provider at construction and refresh. Starting without a refresh defers string markup parsing until the first paint. Nested displays can refresh parent providers that return strings or Text. The console retains the staged frame for other parent types because its stack has a single concrete element type.

`Spinner.render(time)` returns a `rich.table.Cell`. Match `.Text` for a text label or `.Grid` for a different renderable. Both can be printed directly. Explicit rendering advances the spinner itself. Because Blood passes the renderable to the console by shared view, each console tracks playback for up to 256 recently encountered animations. Repeated prints and live refreshes use the first frame as the time origin. Borrowed measurement and standalone `__rich_console__` calls read playback without committing it. Use `LiveRender.render` on the mutable value to retain the measured height across calls.

## Defaults and positional arguments

The [default comparison](reference/DEFAULTS.md) counts overloads separately. Review the following groups when changing a signature.

- Blood accepts labels for a trailing options struct. Ordinary positional parameters with defaults still require all earlier arguments. For example, use `ProgressBar.new(.Some(100.0),50.0,.Some(0))` to request a 50% bar with the available width.
- For generic parameters, pass `""` for a blank print or use `Live.empty()?` and `RenderableColumn.empty()`. To print just an ending, use `console.print("",end: "!")?`. Blood rejects a string default for an arbitrary type parameter.
- A console service selected implicitly by the executable cannot hold state initialized by a layer. Blood requires an explicit `provide { rich.ConfiguredConsole }` scope for persistent state. The default provider constructs a fresh console. The program must put a modified snapshot back with `ConsoleConfiguration.replace` before another module-level call can see those changes.
- Numeric defaults such as 10 and 10.0 represent the same value in their respective types. Padding integers and tuples are normalized to vectors. Empty vectors and maps represent omitted collections. Empty strings stand for missing names, styles, links, and optional formats. Some calls cannot distinguish an explicitly empty value from omission. Omit console dimensions for automatic sizing. The native default uses `std.u64.MAX` to distinguish omitted dimensions from explicit zero values. A zero tab size selects the inherited setting.
- The theme, pager, box, local-variable limits, translation tables, export format and highlighter defaults resolve to native constants, factory functions or built-in behavior. The console and traceback adapters select their own defaults in the absence of a host. `ConsoleOptions.update()` makes no changes. Use `.Some(.None)` for an explicit height reset. For markup, highlighting, wrapping, overflow and justification, omission preserves the current override, `.Some(value)` sets it and `.None` clears it. Unset markup and highlighting resolve against the rendering console.
- Both `print_json` functions take an optional string. Use `c.print_json(.Some("null"))?` for an explicit JSON null and `c.print_json(.None,data: value)?` for a decoded value. This preserves the distinction between valid JSON text and an omitted source. `c.print_json()?` prints null. Both forms use the console print path, including render hooks and console styles, so callers must handle the print errors as well as `std.json.Bad`. `JSON.new` continues to take a string. For indentation, use `.None` for compact output, `.Some(2)` for two spaces or `.Text("\t")` for tabs.
- Each `ExceptionValue` has an ID that survives cloning. Pass a vector of IDs to `_visited_exceptions` to seed the shared set for one extraction. Blood borrows the input vector, so callers do not see additions to that set. A Blood descriptor receives a typed syntax object, so it does not take a separate Python class argument. For prompt instance calls, an explicit stream needs the preceding default argument, which may be `.None`. Functions that act as Python decorators take the decorated value or its result explicitly.

## Native representations

`ProgressBar.percentage_completed()?` raises a checked `rich.progress_bar.ZeroDivisionError` for a zero total. Rendering the same bar succeeds. Use `animation_time` to select a fixed pulse frame. Without it, the pulse uses monotonic time independently of the console clock. A `BarColumn` supplies the task clock, clamps a numeric width to at least one cell and treats negative totals and completed counts as zero. A standalone `ProgressBar` keeps its signed width, including zero for automatic rendering.

Both constructors accept resolved styles through the trailing `ProgressStyles` options record. Blood requires concrete types for parameters with defaults. Use `resolved_style`, `resolved_complete_style`, `resolved_finished_style` or `resolved_pulse_style` with `.Some(style)` to override the corresponding name. Supply earlier positional arguments first. The same fields can be set directly on either object.

Use `.Some(layer)` for the optional `Style` inputs of `Console.render_lines`, `Segment.apply_style`, `Segment.adjust_line_length`, `Segment.split_and_crop_lines` and `Segment.set_shape`. The three vertical alignment methods take a required `Style` directly. On padding, `.None` leaves the segment unstyled and `.Some(rich.style.Style.null())` stores an explicit empty style. A linked style used as padding retains its ID. Applying it as a base creates a fresh ID for each styled segment.

Segment shaping takes signed lengths, widths and heights. The vertical alignment methods treat a negative height as the stop index of a slice. `set_shape` keeps every original row even when the requested height is smaller. Console dimensions use unsigned values. A zero-height `render_lines` call returns immediately, including when the input contains invalid markup.

`Segment.split_cells(cut)?` uses scalar boundaries, including inside combining sequences. `Segment.divide(segments,cuts)?` takes signed positions and retains empty styled segments at repeated cuts. Blood reports `rich.segment.InvalidCut` for a negative split or a backwards cut that Rich rejects with an assertion. As in Rich, a cut of `-1` ends division.

`Segment.control` is a vector. An empty vector ordinarily means no controls. Set `control_present: true` to preserve Python’s explicit empty list when constructing a segment directly. Control factories do this automatically. As in Rich, `is_control()` tests presence while rendering and filtering test whether the vector contains any codes.

Use `Styled.new(renderable, style)` with a style name or a `Style` object. The wrapper resolves a name against the rendering console. A supplied object keeps its color and metadata even when the theme overrides that color name. Child styles take precedence.

`Rule.new` and `Console.rule` accept an optional `styled_title` and `resolved_style` after the original arguments. Blood needs concrete types for the optional title and style, so use these inputs for a `Text` title or a `Style` object. String titles are parsed as markup. The render protocol borrows the rule, so tab expansion and truncation operate on a copy. Rendering at a wider width later uses the original title. Python Rich can retain the earlier truncation in a supplied `Text` object. Invalid characters or alignment raise `rich.rule.InvalidRule` with Rich’s message.

```blood
let title = rich.text.Text.new("Results","italic")
let line = rich.style.Style.parse("blue")?
console.rule("",styled_title: .Some(title),resolved_style: .Some(line))?
```

For `Panel.new` and `Panel.fit`, pass `styled_title: .Some(title)` or `styled_subtitle: .Some(subtitle)` to retain a Text value’s spans. Pass `resolved_style: .Some(body)` or `resolved_border_style: .Some(border)` to use a style object in place of the corresponding name. These separate options allow Blood to infer omitted arguments. The border inherits the body style. A title’s base style takes precedence over the border and its inline spans.

Panel width, height and padding take signed values. Width and height are optional. Supply one, two or four padding dimensions in a vector. A height of two leaves room for the borders alone. A fitted panel still measures its content to determine the border width.

Inspection renders the default public attributes, documentation and nested values for strings, booleans, integers and floats. The built-in documentation and hidden string member count follow CPython 3.14. For custom values and method or dunder listings, inspection accepts `attributes`, `method_names` and `doc` as explicit metadata. Explicit attribute maps and method or dunder listings use the supplied title, documentation, and member data with a plain value. Blood cannot enumerate Python members or infer whether they are callable.

`Syntax.stylize_range` accepts a style name or a resolved `Style`. Pass positions as pairs of unsigned integers with one-based line numbers and zero-based Unicode character columns. Columns beyond the line clamp to its end. If either line lies outside the highlighted text, the whole range is ignored.

`Syntax.guess_lexer` uses the aliases and filename patterns from Pygments 2.21.0. With no source it looks up the file extension as an alias. With source it first considers filename patterns, including names such as `Makefile` and `Dockerfile`. For ambiguous patterns, native source checks cover common templates, CMake, Coq, MATLAB, Objective-C, Perl and SQL. Other content-based decisions can differ from Python lexer plugins or their analysis methods. You can set the lexer explicitly with `Syntax.new` or `Syntax.from_path`.

Syntax colors are generated from the 50 styles in Pygments 2.21.0. The Blood syntax library assigns its own token categories. Its lexer coverage and token boundaries can differ from Pygments. Markdown uses Blood's GFM parser with Rich's display conventions. Extension parsing and nested inline constructs can differ from markdown-it-py.

## Custom representations

Use `@derive(rich.repr.Auto)` on a non-linear struct whose fields implement `rich.pretty.Represent` to generate `__rich_repr__`, `__repr__`, pretty printing and console output from its fields. Required fields become positional arguments. Fields with literal defaults become named arguments and disappear when they equal the default. Blood exposes computed defaults to derive code without the original expression. The derive keeps those fields visible to avoid evaluating an initializer again. For a computed default, use a custom representation to state the value that should be omitted.

```blood
@derive(rich.repr.Auto)
pub struct Bird { pub name: str, pub eats: Vec<str>, pub fly: bool = true }

@derive(rich.pretty.Represent)
@rich.pretty.Represent(angular: true)
pub struct Aviary { pub bird: Bird }

impl rich.repr.RichReprResult for Aviary {
    fn __rich_repr__(value: Self) -> Vec<rich.repr.Argument> {
        [rich.repr.Argument.new(value.bird)]
    }
}
```

Use `Argument.new(value)` for a positional value or `Argument.new(value, "label", .Some(default_value))` for a named value with a default. Each value must implement `rich.pretty.Represent`. The typed constructor retains the nested representation so width, string and depth limits can be applied later. The field `Argument.value` accepts an already formatted literal for types that supply their own representation.

`Console.print` pretty-prints these objects. Direct `render`, `render_lines` and `measure` calls require a renderable. Pass `rich.pretty.Pretty.new(value)` to those methods. A type with a separate console renderer can implement `rich.pretty.Represent.to_node` manually and call `rich.repr.object_node(value, "Name")` to reuse its custom arguments.

`pretty_repr(node)` renders a prepared `Node`. An explicit `traverse(node)` or a node inside a list describes the node's fields. Blood represents children with a vector. When it is empty, the representation infers the distinction between Python's `None` and `[]` from the container metadata.

The derives adapt Rich's class decorators to Blood's compile-time traits. Blood has no Python class object to decorate at runtime. The functions `rich.repr.auto(name, object, angular)` and `rich.repr.rich_repr(name, arguments, angular)` format a value or a list of arguments explicitly. Default comparisons use the representation of each value. Objects whose equality differs from their representation can implement their own omission rule in `__rich_repr__`.

## Conversion and type inspection

`rich.protocol.rich_cast(value)` has a statically known return type and performs one conversion. For a custom type that defines `__rich__`, derive `rich.console.ConsoleRenderable` on each converting type. Console rendering, measurement and segment generation will then follow the chain. Types in a cycle can override `cast_repr` in the `RichCast` implementation to customize the displayed representation. The default is the type name in angle brackets. Direct printing uses that representation for a cycle. Rendering through a container, `Console.render` or `Console.render_lines` propagates `rich.errors.NotRenderableError`.

```blood
@derive(rich.console.ConsoleRenderable)
pub struct Greeting { pub name: str }

impl rich.console.RichCast<rich.text.Text> for Greeting {
    fn __rich__(value: Self) -> rich.text.Text {
        rich.text.Text.new("Hello, ${value.name}", "green")
    }
}
```

When implementing the render protocol manually, declare `fails { rich.errors.MarkupError, rich.errors.NotRenderableError, rich.errors.MissingStyle }` on the render and measurement methods. Blood requires implementations to match the trait’s full list of errors.

Pass `Greeting { name: "Ada" }` directly to `console.print` or `rich.panel.Panel.fit`. The compiler generates the render methods and conversion type from the conversion. Python attribute discovery has no runtime counterpart in Blood, so a type that synthesizes attributes dynamically must supply an explicit representation.

The three internal method resolution order helpers use `rich._inspect.TypeInfo` for a class and its ordered ancestors. Strings, 64-bit numbers, booleans, vectors and string-keyed maps expose their built-in equivalents. For a custom value, implement `TypeHierarchy.class_info` and supply the linearized ancestors, excluding the class itself. The helper adds `builtins.object` when absent.

The 21 version-specific Python data modules share the native `rich.cells.cell_table(version)` decoder. The optional Kernel32 service replaces the Python `windll` object. The remaining unmatched internal declarations are generic variables and a callback type.

## Command-line entry points

Blood uses compiled executables in place of Python's module launcher. Build `rich.commands.main` for the dispatcher, or use the `main` function in `rich.json`, `rich.markdown`, `rich.syntax`, `rich.default_styles`, `rich.emoji` or `rich.diagnose` directly. Blood requires a lowercase executable namespace, so the feature card runs as `rich.demo.main`. Its constructor is `rich.__main__.make_test_card()`. Blood's command parser supplies usage text and diagnostic wording. Invalid JSON reports its line and column. File errors use the platform's I/O description. The Markdown pager respects the native system pager settings described above.
