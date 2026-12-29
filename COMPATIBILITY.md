# Interface mapping

The source contract is Textualize Rich 15.1.0 at the revision in UPSTREAM. Keep the Python spelling of every public module, type, field and operation.

Blood 0.0.26 uses dotted namespaces, companion functions and explicit borrowing. Use `rich.color.Color.parse("red")` and `rich.text.Text.new("hi")`. Computed Python properties such as `ColorTriplet.hex` are methods. Reserved names use the raw identifier syntax, such as `Control.r#move`. Python exceptions map to typed failures. Blood supports trailing defaults and labeled fields on an options struct. For example, use `Console.new(width: 28, highlight: false)`. Optional values use `.Some(value)` or `.None`. A Python variadic sequence maps to a Blood vector. Module objects requiring runtime construction, including box presets, use zero-argument functions. Span offsets count Unicode code points.

## Outstanding differences

The checklist tracks unfinished behavior. The inventory is a source reference, not a compatibility claim. The package currently targets native Blood callers. No Python import bridge has been implemented. Numeric values are bounded by Blood field types. Pure width helpers use the latest table for auto. The environment-aware `rich._unicode_data.load()` reads UNICODE_VERSION. Numeric versions select the nearest supported version at or below the request, bounded by the oldest table. Cell length caching, complete exception parity and platform-specific behavior require review.

Blood reserves the method name `copy`. Use the built-in `.clone()` for Python `Text.copy()`.

Use a vector for multiple positional print objects of the same type. Blood generic constraints require a common element type. The scoped `rich.ConfiguredConsole` provider preserves settings and captured output across calls to the module-level functions. Function callbacks stay local to a console because Blood shared state requires portable data. A tree owns its children. `Tree.add` returns the child index for use with `tree.children[index]`.

[Name coverage](REVIEW.md) and [parameter coverage](SIGNATURES.md) flag remaining differences. These reports cannot establish runtime equivalence.

## Runtime integrations under review

- Blood runs without the Python interpreter. For interactive hosts, provide `rich._extension.Interactive`, call `rich.pretty.install()` and `rich.traceback.install()`, and obtain a shell through `rich._extension.InstalledHooks.current()`. The host passes results to `displayhook` and structured traces to `excepthook`. These handlers do not change CPython's global hooks.
- A traceback takes explicit frame data. Python frame inspection and exception-chain discovery have no direct equivalent in this runtime.
- Prompt streams currently take input text. The default input source is the provided standard input service. Hidden prompts require a TTY.
- The JSON encoder accepts Blood values implementing `std.Json`. Use `.None` for compact output and `.Some(n)` for an indentation width. The current implementation accepts strict JSON and cannot encode non-finite numbers or arbitrary Python objects.
- Windows terminal detection uses environment hints and a TTY check. The optional Win32 package exposes the legacy console API. Windows runtime testing and automatic selection of the adapter remain open. SVG and HTML tests cover plain text, styled Unicode text and multiple lines. Other titles, fonts, themes and dimensions need further comparison.

## Protocol and type mappings

Python aliases such as `StyleType`, `RenderableType`, `TextType` and `PaddingDimensions` describe unions. Blood has no transparent type aliases. The native API accepts concrete values, generics or tagged variants according to the operation. Fixed sets of strings such as `AlignMethod` use refinements. Callback types are written as function types. Generic variables such as `T`, `DefaultType` and `ProgressType` are declared on their functions and structures. The `copy` restriction also applies to `ConsoleOptions`, `Style` and `Column`.

For mixed table rows, pass a `Vec<rich.table.Cell>` with variants such as `.Raw("key")`, `.Text(value)`, `.Panel(panel)` and `.Grid(inner_table)`. Uniform rows accept a slice of the underlying type. The console evaluates these cells at the available width. The typed `RichCast<R>` protocol expresses a conversion to a statically known type. Automatic recursive lookup on arbitrary runtime objects is still limited.

[Internal module coverage](INTERNAL.md) lists implementation modules separately. The generated Unicode tables are packed into lookup functions, one per version and data kind. The `windll` objects used by ctypes are replaced by an optional Blood service.
