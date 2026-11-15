SQLite: quoted identifiers in PRAGMA statements lose their quoting

When a `PRAGMA` statement uses a quoted pragma name or a quoted schema name, sqlglot drops the quotes, so the generated SQL is no longer equivalent to the input.

```python
import sqlglot
sqlglot.parse_one('PRAGMA "a b"', read="sqlite").sql(dialect="sqlite")
```

Expected behaviour (SQLite dialect, input -> output):

- `PRAGMA "a b"` -> `PRAGMA "a b"`
- `PRAGMA "select"` -> `PRAGMA "select"`
- `PRAGMA "a""b"` -> `PRAGMA "a""b"`
- `PRAGMA [a b]`, ``PRAGMA `a b` `` and `PRAGMA 'a b'` -> `PRAGMA "a b"` (other quoting styles are normalised to double quotes)
- `PRAGMA "x; SELECT 123"` -> `PRAGMA "x; SELECT 123"`
- `PRAGMA main."table_info"(items)` -> `PRAGMA main."table_info" = items`
- `PRAGMA "aux db".table_info(items)` -> `PRAGMA "aux db".table_info = items` (the same normalisation of `[aux db]`, `` `aux db` `` and `'aux db'` to `"aux db"` applies to the schema part)
- `PRAGMA "aux db".table_info = 'items'` -> unchanged

Unquoted PRAGMA statements must keep working as before.
