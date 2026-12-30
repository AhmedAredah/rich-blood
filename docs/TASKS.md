# Conversion and review

[UPSTREAM](../UPSTREAM) pins the source revision. The [module checklist](MODULES.md) tracks implementation and test evidence. Compare the [source signatures](reference/api.json) with the [interface mapping](COMPATIBILITY.md) for language differences. Each combination of arguments still needs behavioral verification.

## Verification milestones

- [x] Generate a declaration inventory and separate spelling and parameter comparisons.
- [x] Test all 21 bundled Unicode width tables and version selection.
- [x] Compare reference renders for Markdown and syntax layout.
- [x] Compare HTML and SVG output for plain, styled Unicode and multiline text, custom templates, themes and font ratios.
- [x] Build a separate application and compare console, emoji, panel and table output with Python Rich.
- [x] Audit the differences in parameter names, argument order, defaults and protocols and enforce the reviewed mappings with automated checks.
- [ ] Verify all runtime edge cases in the [interface mapping](COMPATIBILITY.md) against the pinned Python implementation.
- [x] Compare notebook MIME output and verify publication through a local IPython kernel.
- [x] Cross-compile all ten Kernel32 bindings to Windows objects.
- [ ] Run the Windows adapter on a native Windows console.
- [x] Compare Python default arguments to native declarations and report required arguments, expressions and differing literal values.
- [x] Review the remaining default values, including optional object arguments and the difference between unset and empty values.
- [x] Resolve inherited Rich members and check concrete methods, including defaults provided by Blood traits.
- [x] Compare prompt validation, retry output, typed defaults and choice spelling against the pinned Python implementation.

## Integration evidence

- The feature card uses an English Unicode example with accents, fullwidth letters and emoji. The comparison renders the same sample through the pinned Python card at 80 and 120 columns.
- The isolated consumer compares the full console sample with Rich, including a custom two-step conversion inside a panel, prompt hooks and successive requests on a single input stream. The renderer fixtures include the complete demonstration at 80 and 120 columns.
- The data audit checks the Unicode versions, emoji, spinner sequences, default styles and syntax palettes. It compares the native decoder output with the pinned Python dependencies.
- Conversion tests cover nested cycles, sibling renderables, logging, measurement, custom endings and the errors raised by strict rendering. Console fixtures check alignment, explicit zero dimensions, inherited settings and markup validation.
- The notebook test publishes both MIME types through a local IPython kernel. It does not exercise a browser frontend.
- The Markdown fixtures extract all nine input documents from the eight pinned upstream tests. They compare truecolor output including hyperlink targets, with generated OSC 8 identifiers normalized. Extra cases cover nested lists and quotes, image captions, table cells containing literal markup, Unicode URLs and keyboard input tags.
- Lexer comparisons exercise 927 aliases, 861 filename examples and 70 source-dependent cases against the pinned Rich and Pygments versions. The source cases include competing template languages, PHP documents, Objective-C headers, CMake declarations and Perl shebangs.
- The syntax fixtures use the Python source example from the pinned upstream tests. Comparisons cover line numbers, highlighting, indent guides, multiple themes, import aliases, background overrides, tab stops, padding and console wrapping. Public highlighter tests check the trailing newline, byte order mark, tab size and line range behavior.
- The external consumer compares ten file encodings through both Syntax and Theme, including explicit byte orders, mixed line endings and non-BMP characters. Five malformed inputs must fail. Reader tests cover the five accepted open modes, mixed buffered reads, exact line hints for files and byte vectors, display ownership, iteration, failed seeks, signature handling, invalid input policies and progress in bytes.
- The cell audit checks interval endpoints that are valid Unicode scalars, verifies every widening selector and compares all parameterized grapheme spans from the pinned tests. The benchmark validates split positions for ASCII, box drawing, Greek, mixed scripts and emoji.
- Segment tests use the pinned split positions, check both cell lengths at every boundary of mixed-width samples, and compare repeated cuts, control sequences, combining marks, joined emoji and row padding.
- Simulated Windows tests cover control dispatch, legacy stderr, virtual terminal stdout, redirected handles and explicit color suppression. The cross-compilation probe checks mode selection and Kernel32 imports. The adapter tool includes a read-only probe for an attached Windows terminal.
- Event metadata comparisons use the pinned markup parser for valid and malformed tags. They include nested tuples, equal dictionary keys, raw and byte strings, Unicode escapes, radix integers and complex numbers.
- Custom format comparisons cover numeric task attributes, missing fields, markup boundaries, escaped braces, nested widths, SVG geometry and string indexing. Logging tests verify that numeric line and level fields retain their types.
- Native worker tests cover redraws during idle work, manual refreshes, frame selection, queued updates, cursor restoration, invalid rates and denied thread creation.
- Eighteen live-display comparisons cover empty and inactive sessions, alternate screens, nested and deferred refreshes, wrapped content and ten-step displays under each overflow mode. The assertions compare the full terminal output, including cursor controls.
- Command tests exercise file and standard input, redirected color under several terminal environments, syntax wrapping with line numbers, JSON failures and help text. The emoji comparison checks the entire catalog and HTML document.
- Highlighter comparisons cover overlapping alternatives, empty words, Unicode case pairs, named groups, callback metadata and the order of console and markup styles. ANSI cases include incomplete RGB sequences.
- Wrapping comparisons cover fullwidth Latin letters, joined emoji, leading spaces, long words, hidden and explicit overflow settings, disabled wrapping, justification and the layout fields retained after dividing a line. The isolated application prints a dictionary with both default and narrow widths.
- The command tests attach a 36-by-24 pseudo-terminal on POSIX. Fifteen comparisons cover terminal sizing, explicit columns, color depth, disabled colors and dumb terminals for JSON, Markdown and syntax.
- Logging tests cover Unicode level names, duplicate filters, timestamp overrides and nested panels sharing a row with a source path. Log formatting checks compare the percent and brace styles with Python logging and capture a Rich handler with the time column disabled. Cases include timestamp precision, signed and alternate numeric forms, Unicode strings and user-supplied fields.
- Mixed print comparisons cover text separators and endings, per-item alignment, styled output, control commands, recording and terminal detection. Native tests exercise layout refresh after tuple, vector and group printing.
- Typed cell tests cover panels containing styled text and tables, pretty-printed dictionaries with custom options, literal status text across spinner changes and terminal controls in grouped and nested cells. Table comparisons cover border and padding segment styles, empty tables, label endings, leading, fixed widths, nonwrapping columns and ratio allocation beside empty cells.
- Tree comparisons cover measurements, ASCII and Unicode guides, Windows guide selection, hidden roots, highlighting, wrapping and background colors. Layout comparisons include split content, empty constructors and updates, narrow screen refreshes, segment boundaries, visible child order, hidden and split subtree refreshes, tree summaries and markup overrides.
- Panel comparisons include nested fit measurements, segment boundaries, narrow widths, fixed heights, vertical alignment, tabbed titles, subtitles, styled headings, emoji and independent content highlighting. Table and column fixtures cover collapsed asymmetric padding, hidden multiline cells, invalid padding lengths and fixed widths that cannot fit.
- Screen tests compare empty and mixed child groups, clipping to terminal height, custom text endings and cursor and bell controls with and without a terminal.
- Representation tests compare automatic field discovery, default omission, angular forms, nested renderings and error messages for direct rendering against the pinned Rich implementation. The external application constructs both an automatically derived type and a manual `__rich_repr__` implementation.
- Pretty tests cover narrow output, depth and string limits, expanded objects and named tuples, literal spans, prepared nodes and dataclass traversal. A test value rejects any attempt to format entries beyond list or dictionary limits.
- Inspection comparisons use the public console entry point for short, long and quoted strings, booleans, signed and unsigned integers and floating-point numbers. They cover default documentation, narrower widths, custom titles and hidden values.
- Structured traceback comparisons cover shared exceptions, distinct exceptions with equal messages, previsited groups, chained group rendering, syntax notes and guard and omit locals. A list truncated during extraction retains its original omitted count in the locals panel.
- Prompt comparisons distinguish five labeled optional defaults from five positional calls where an explicit stream needs a preceding `.None`. Styled validation messages retain their text and style in direct validation callbacks.
- Theme checks cover full configuration round trips through memory and disk, Unicode indentation, source locations for duplicate entries, fallback style resolution, temporary contexts and full justification. They compare all default styles, custom colors and metadata, typed and named hyperlinks, and explicit empty metadata. Palette comparisons cover plain and truecolor tables with a theme override.
- Spinner and status comparisons cover measured grids, styled and empty labels, deferred speed changes and animation replacement. Native tests exercise grouped printing, console snapshots, finished column markup and reverse playback.
- Progress bar comparisons cover fractional cells, zero totals, fixed pulse frames and missing styles across standard, 256-color, truecolor and Windows palettes.
- Segment representation tests check style objects and terminal control tuples against Python, including enum names, values, numeric parameters and window titles.
- Tracebacks use the pinned renderer as a reference for source windows, locals, missing or suppressed files, hidden frames, syntax errors, notes, exception groups and chained errors. A 12,000-line input checks that highlighting stops at the end of the context window while preserving gutter width.
- Styled table tests check literal titles, captions, headers, footers and nested content. Text composition checks both styled text and string-style pairs. Theme tests include default sections, continuation lines, option references, URL delimiters, interpolation depth and cycles.
- Style comparisons cover foreground and background errors, incomplete attributes, Unicode RGB components, missing theme names and precedence between top-level markup and print styles. Overlapping spans use a custom theme that overrides a color name. Regression tests change the theme after rendering and check that the recorded segments retain their original style.
- Constructor review includes generated named-tuple and dataclass signatures. The inventory derives them from annotated fields and excludes fields declared with `init=False`. Consumer tests exercise a styled column. Record tests cover field order, defaults, empty children and controls.
- Typed style comparisons include swatches with custom names, Windows color indices and spaced RGB channels. They cover segment splitting, link stripping, color removal, control codes and metadata on spaces inserted by full justification.
- Color tests compare all 256 indexed entries, all 16 Windows entries, grayscale rounding ties and the HLS saturation threshold. They also check explicit swatches under a theme that redefines the color name.
- The contract check runs with both source review tools. It rejects new gaps even if the generated Markdown reports have been updated. The signature review compares the ordering of all shared parameters, including signatures with additional typed inputs.
