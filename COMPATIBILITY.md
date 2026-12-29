# Interface mapping

The source contract is Textualize Rich 15.1.0 at the revision in UPSTREAM. Keep the Python spelling of every public module, type, field and operation.

Blood 0.0.26 uses dotted namespaces, companion functions and explicit borrowing. Use `rich.color.Color.parse("red")` and `rich.text.Text.new("hi")`. Computed Python properties such as `ColorTriplet.hex` are methods. Reserved names use the raw identifier syntax, such as `Control.r#move`. Python exceptions map to typed failures. Blood uses explicit arguments for Python function defaults and struct field defaults for options. A Python variadic sequence maps to a Blood vector. Module objects requiring runtime construction, including box presets, use zero-argument functions. Span offsets count Unicode code points.

## Outstanding differences

The checklist tracks unfinished behavior. The inventory is a source reference, not a compatibility claim. The package currently targets native Blood callers. No Python import bridge has been implemented. Numeric values are bounded by Blood field types. Automatic Unicode version selection currently uses the latest table. Unknown versions also select that table. Cell length caching, complete exception parity and platform-specific behavior require review.

Blood reserves the method name `copy`. Use the built-in `.clone()` for Python `Text.copy()`.
