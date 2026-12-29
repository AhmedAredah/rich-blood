# Internal module review

Source declarations matched by spelling only. Properties, inheritance, constructors, defaults, generated methods and dynamic behavior still need manual review. See api.json for signatures.

Private data modules may be compiled into lookup functions. See tools/data.py for Unicode tables, color palettes, emoji codes and spinner frames.

| Module | Found | Unmatched |
|---|---:|---|
| rich.__main__ | 4 |  |
| rich._emoji_codes | 1 |  |
| rich._emoji_replace | 0 |  |
| rich._export_format | 2 |  |
| rich._extension | 1 |  |
| rich._fileno | 1 |  |
| rich._inspect | 3 | `get_object_types_mro`, `get_object_types_mro_as_strings`, `is_object_one_of_types` |
| rich._log_render | 3 | `FormatTimeCallable` |
| rich._loop | 3 | `T` |
| rich._null_file | 21 |  |
| rich._palettes | 3 |  |
| rich._pick | 1 |  |
| rich._ratio | 7 |  |
| rich._spinners | 1 |  |
| rich._stack | 3 | `T` |
| rich._timer | 1 |  |
| rich._unicode_data | 3 |  |
| rich._unicode_data._versions | 1 |  |
| rich._unicode_data.unicode10-0-0 | 0 | `cell_table` |
| rich._unicode_data.unicode11-0-0 | 0 | `cell_table` |
| rich._unicode_data.unicode12-0-0 | 0 | `cell_table` |
| rich._unicode_data.unicode12-1-0 | 0 | `cell_table` |
| rich._unicode_data.unicode13-0-0 | 0 | `cell_table` |
| rich._unicode_data.unicode14-0-0 | 0 | `cell_table` |
| rich._unicode_data.unicode15-0-0 | 0 | `cell_table` |
| rich._unicode_data.unicode15-1-0 | 0 | `cell_table` |
| rich._unicode_data.unicode16-0-0 | 0 | `cell_table` |
| rich._unicode_data.unicode17-0-0 | 0 | `cell_table` |
| rich._unicode_data.unicode4-1-0 | 0 | `cell_table` |
| rich._unicode_data.unicode5-0-0 | 0 | `cell_table` |
| rich._unicode_data.unicode5-1-0 | 0 | `cell_table` |
| rich._unicode_data.unicode5-2-0 | 0 | `cell_table` |
| rich._unicode_data.unicode6-0-0 | 0 | `cell_table` |
| rich._unicode_data.unicode6-1-0 | 0 | `cell_table` |
| rich._unicode_data.unicode6-2-0 | 0 | `cell_table` |
| rich._unicode_data.unicode6-3-0 | 0 | `cell_table` |
| rich._unicode_data.unicode7-0-0 | 0 | `cell_table` |
| rich._unicode_data.unicode8-0-0 | 0 | `cell_table` |
| rich._unicode_data.unicode9-0-0 | 0 | `cell_table` |
| rich._win32_console | 40 | `windll`, `windll` |
| rich._windows | 5 | `windll`, `windll` |
| rich._windows_renderer | 1 |  |
| rich._wrap | 3 |  |
