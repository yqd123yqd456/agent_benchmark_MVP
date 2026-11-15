DuckDB/SQLite: a JSON key containing an apostrophe raises `TokenError`, losing the statement

```python
import sqlglot
sqlglot.parse_one("SELECT a -> 'it''s' FROM t", read="duckdb")
# sqlglot.errors.TokenError: Error tokenizing 'it''
```

The same happens with `read="sqlite"` and with the `->>` operator. The input is valid SQL in both dialects and the apostrophe is escaped correctly; the literal is handled fine anywhere else (`SELECT 'it''s' FROM t` round-trips). It fails only where the literal is the operand of `->` / `->>`.

Expected behaviour: an operand of `->` / `->>` that cannot be read as a JSON path is treated like any other operand that is not a valid JSON path: the statement parses, the literal is kept as written and the statement round-trips unchanged in both dialects, e.g. `SELECT a -> 'it''s' FROM t`. In SQLite this goes through the existing fallback, which logs its usual `Invalid JSON path syntax` warning once per such operand.
