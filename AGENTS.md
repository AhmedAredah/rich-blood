# Rich compatibility contract

The user's standing rule for this project is to preserve the exact user-facing API of Python Rich. Preserve module paths, names, constructor and method arguments, order, defaults, return behavior, errors, protocols and output. Only change an interface when Blood requires it. Record each unavoidable difference and its reason in docs/COMPATIBILITY.md. Do not silently replace a public entry point with a convenience API.

Compare against the pinned Textualize/rich source in ../rich-python. Account for every module and verify behavior against upstream tests and rendered fixtures. Review API coverage separately from implementation and runtime behavior. Never count a declaration, stub, or a call back into Python Rich as a completed Blood implementation.

Before the first release, replace superseded Blood interfaces in place. Update all callers, examples and tests in the same change. Remove obsolete aliases and migration notes. Keep features that belong to the pinned Rich API, including support for older Windows consoles.

Use English in place of Chinese sample text in documentation, demonstrations and tests. Use fullwidth Latin letters when an example needs double-width characters. Preserve the library’s Unicode tables and input handling.
