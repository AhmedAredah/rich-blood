# Conversion and review

Pinned source revision in UPSTREAM. The full module list is in MODULES.md and source signatures are in reference/api.json.

- [x] Pin Rich, preserve its license, inventory source declarations and protocol hooks.
- [x] Port cell measurement, color models, palettes, styles, themes, emoji, ANSI and markup.
- [x] Port Text, Segment, Console, rendering protocols, measurement and recording.
- [x] Port tables, panels, alignment, columns, rules, layout, trees and screens.
- [x] Port status, spinners, progress, live updates, prompts, input and file wrappers.
- [x] Port pretty printing, inspect, logging, traceback, JSON, Markdown and syntax.
- [x] Verify Unix terminal, notebook, export, command-line and extension integrations.
- [x] Exercise the platform-independent Windows adapter paths and inspect the cross-compiled Windows objects.
- [x] Review 1. Compare public symbols, signatures, defaults, properties and protocols to the pinned release.
- [x] Review 2. Compare output, errors, state and side effects against upstream fixtures and tests.
- [x] Review 3. Test installation and consumer examples in a clean environment. Record differences in the interface mapping.

The port milestones record native implementations. The separate module checklist tracks API and behavior review. Neither count guarantees identical behavior for arbitrary inputs. The [interface mapping](COMPATIBILITY.md) describes the remaining differences and typed alternatives.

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
- [x] Rebuild and repeat behavior and installation reviews after the remaining ports.
- [x] Compare Python default arguments to native declarations and report required arguments, expressions and differing literal values.
- [x] Review the remaining default values, including optional object arguments and the difference between unset and empty values.

- [x] Resolve inherited Rich members and check concrete methods, including defaults provided by Blood traits.
- [x] Compare prompt validation, retry output, typed defaults and choice spelling against the pinned Python implementation.

## Integration evidence

- The isolated consumer compares the full console sample with Rich, including a custom two-step conversion inside a panel, prompt hooks and successive requests on a single input stream. The renderer fixtures include the complete demonstration at 80 and 120 columns.
- The data audit checks the Unicode versions, emoji, spinner sequences, default styles and syntax palettes. It compares the native decoder output with the pinned Python dependencies.
- Conversion tests cover nested cycles, sibling renderables, logging, measurement, custom endings and the errors raised by strict rendering. Console fixtures check alignment, explicit zero dimensions, inherited settings and markup validation.
- The notebook test publishes both MIME types through a local IPython kernel. It does not exercise a browser frontend.
- The Windows test uses a simulated console for control dispatch and checks the real adapter at compile time. The adapter tool also contains a read-only probe for an attached Windows terminal.
- The [interface mapping](COMPATIBILITY.md) records the remaining differences in defaults, dynamic protocols, live refresh and console state. Module review means there is implementation and test evidence for each module. It does not establish compatibility for every combination of arguments.
- The Markdown fixtures extract all nine input documents from the eight pinned upstream tests. They compare truecolor output including hyperlink targets, with generated OSC 8 identifiers normalized. Extra cases cover nested lists and quotes, image captions, table cells containing literal markup, Unicode URLs and keyboard input tags.
- Lexer comparisons exercise 927 aliases, 861 filename examples and 70 source-dependent cases against the pinned Rich and Pygments versions. The source cases include competing template languages, PHP documents, Objective-C headers, CMake declarations and Perl shebangs.
- The syntax fixtures use the Python source example from the pinned upstream tests. Comparisons cover line numbers, highlighting, indent guides, multiple themes, import aliases, background overrides, tab stops, padding and console wrapping. Public highlighter tests check the trailing newline, byte order mark, tab size and line range behavior.
- The external consumer compares ten file encodings through both Syntax and Theme, including explicit byte orders, mixed line endings and non-BMP characters. Five malformed inputs must fail. Reader tests cover signature handling after a seek, invalid input policies and progress in bytes.
- The cell audit checks interval endpoints that are valid Unicode scalars, verifies every widening selector and compares all parameterized grapheme spans from the pinned tests. The benchmark validates split positions for ASCII, box drawing, Greek, mixed scripts and emoji.
- Windows output tests distinguish legacy stderr, virtual terminal stdout, redirected handles and explicit color suppression. The cross-compilation probe renders styled text through the same mode selection and checks the Kernel32 imports. A native Windows TTY remains unverified.
- Event metadata comparisons use the pinned markup parser for valid and malformed tags. They include nested tuples, equal dictionary keys, raw and byte strings, Unicode escapes, radix integers and complex numbers.
- Custom format comparisons cover numeric task attributes, missing fields, markup boundaries, escaped braces, nested widths, SVG geometry and string indexing. Logging tests verify that numeric line and level fields retain their types.
- Native worker tests cover redraws during idle work, manual refreshes, frame selection, queued updates, cursor restoration, invalid rates and denied thread creation.
- Eighteen live-display comparisons cover empty and inactive sessions, alternate screens, nested and deferred refreshes, wrapped content and ten-step displays under each overflow mode. The assertions compare the full terminal output, including cursor controls.
- Command tests exercise file and standard input, redirected color under several terminal environments, syntax wrapping with line numbers, JSON failures and help text. The emoji comparison checks the entire catalog and HTML document.
- Highlighter comparisons cover overlapping alternatives, empty words, Unicode case pairs, named groups, callback metadata and the order of console and markup styles. ANSI cases include incomplete RGB sequences.
- Wrapping comparisons cover CJK text, joined emoji, leading spaces, long words, hidden and explicit overflow settings, disabled wrapping, justification and the layout fields retained after dividing a line. The isolated application prints a dictionary with both default and narrow widths.
- The command tests attach a 36-by-24 pseudo-terminal on POSIX. Fifteen comparisons cover terminal sizing, explicit columns, color depth, disabled colors and dumb terminals for JSON, Markdown and syntax.
- Log formatting checks compare the percent and brace styles with Python logging and capture a Rich handler with the time column disabled. Cases include timestamp precision, signed and alternate numeric forms, Unicode strings and user-supplied fields.
- Typed cell tests cover panels containing styled text and tables, pretty-printed dictionaries with custom options, and literal status text across spinner changes.
- Screen tests compare empty and mixed child groups, clipping to terminal height, custom text endings and cursor and bell controls with and without a terminal.
- Representation tests compare automatic field discovery, default omission, angular forms, nested renderings and error messages for direct rendering against the pinned Rich implementation. The external application constructs both an automatically derived type and a manual `__rich_repr__` implementation.
- Pretty tests cover narrow output, depth and string limits, expanded objects and named tuples, literal spans, prepared nodes and dataclass traversal. A test value rejects any attempt to format entries beyond list or dictionary limits.
- Inspection comparisons use the public console entry point for short, long and quoted strings, booleans, signed and unsigned integers and floating-point numbers. They cover default documentation, narrower widths, custom titles and hidden values.
- Structured traceback comparisons cover shared exceptions, distinct exceptions with equal messages, previsited groups, chained group rendering, syntax notes and guard and omit locals. A list truncated during extraction retains its original omitted count in the locals panel.
- Prompt comparisons distinguish five labeled optional defaults from five positional calls where an explicit stream needs a preceding `.None`. Styled validation messages retain their text and style in direct validation callbacks.
- Segment representation tests check style objects and terminal control tuples against Python, including enum names, values, numeric parameters and window titles.
- Tracebacks use the pinned renderer as a reference for source windows, locals, missing or suppressed files, hidden frames, syntax errors, notes, exception groups and chained errors. A 12,000-line input checks that highlighting stops at the end of the context window while preserving gutter width.
- Styled table tests check literal titles, captions, headers, footers and nested content. Text composition checks both styled text and string-style pairs. Theme tests include default sections, continuation lines, option references, URL delimiters, interpolation depth and cycles.
- Style comparisons cover foreground and background errors, incomplete attributes, Unicode RGB components, missing theme names and precedence between top-level markup and print styles. Overlapping spans use a custom theme that overrides a color name. Regression tests change the theme after rendering and check that the recorded segments retain their original style.
- Constructor review includes generated named-tuple and dataclass signatures. The inventory derives them from annotated fields and excludes fields declared with `init=False`. Consumer tests exercise a styled column. Record tests cover field order, defaults, empty children and controls.
- Typed style comparisons include swatches with custom names, Windows color indices and spaced RGB channels. They cover segment splitting, link stripping, color removal, control codes and metadata on spaces inserted by full justification.
- Color tests compare all 256 indexed entries, all 16 Windows entries, grayscale rounding ties and the HLS saturation threshold. They also check explicit swatches under a theme that redefines the color name.
- The contract check runs with both source review tools. It rejects new gaps even if the generated Markdown reports have been updated. The signature review compares the ordering of all shared parameters, including signatures with additional typed inputs.
