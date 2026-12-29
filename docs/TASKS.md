# Conversion and review

Pinned source revision in UPSTREAM. The full module list is in MODULES.md and source signatures are in reference/api.json.

- [x] Pin Rich, preserve its license, inventory source declarations and protocol hooks.
- [ ] Port cell measurement, color models, palettes, styles, themes, emoji, ANSI and markup.
- [ ] Port Text, Segment, Console, rendering protocols, measurement and recording.
- [ ] Port tables, panels, alignment, columns, rules, layout, trees and screens.
- [ ] Port status, spinners, progress, live updates, prompts, input and file wrappers.
- [ ] Port pretty printing, inspect, logging, traceback, JSON, Markdown and syntax.
- [ ] Verify terminal, notebook, Windows, export, CLI and extension integrations.
- [ ] Review 1. Compare public symbols, signatures, defaults, properties and protocols to the pinned release.
- [ ] Review 2. Compare output, errors, state and side effects against upstream fixtures and tests.
- [ ] Review 3. Test installation and consumer examples in a clean environment. Resolve all unaccounted differences.

## Verification milestones

- [x] Generate a declaration inventory and separate spelling and parameter comparisons.
- [x] Test all 21 bundled Unicode width tables and version selection.
- [x] Compare reference renders for Markdown and syntax layout.
- [x] Compare HTML and SVG output for plain, styled Unicode and multiline text.
- [x] Build a separate application and compare console, emoji, panel and table output with Python Rich.
- [ ] Close remaining parameter, protocol and default-value gaps.
- [x] Compare notebook MIME output and verify publication through a local IPython kernel.
- [x] Cross-compile all ten Kernel32 bindings to Windows objects.
- [ ] Run the Windows adapter on a native Windows console.
- [ ] Rebuild and repeat behavior and installation reviews after the remaining ports.
- [x] Compare Python default arguments to native declarations and report required arguments, expressions and differing literal values.
- [ ] Review the remaining default values, including optional object arguments and the difference between unset and empty values.
