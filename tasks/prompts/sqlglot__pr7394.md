DuckDB: ESCAPE is misplaced when LIKE ANY / LIKE ALL / ILIKE ANY is expanded

Snowflake allows `ESCAPE` on quantified pattern matching, e.g. `x LIKE ANY ('a', 'b') ESCAPE '#'`. For DuckDB this is expanded into one comparison per pattern, joined with `OR` (`ANY`) or `AND` (`ALL`). The `ESCAPE` clause is currently attached to the whole group, which is invalid DuckDB SQL:

```python
sqlglot.transpile("SELECT 'he%lo' LIKE ANY ('he#%lo', 'hello') ESCAPE '#'", read="snowflake", write="duckdb")[0]
# actual:   SELECT ('he%lo' LIKE 'he#%lo' OR 'he%lo' LIKE 'hello') ESCAPE '#'
# expected: SELECT 'he%lo' LIKE 'he#%lo' ESCAPE '#' OR 'he%lo' LIKE 'hello' ESCAPE '#'
```

Expected behaviour (exact output is checked)

- `ESCAPE` is repeated on every comparison of the expansion, for `LIKE ANY`, `LIKE ALL` and `ILIKE ANY` (which expands to `ILIKE`).
- The expansion is not parenthesized when it is a whole expression, as above. As an operand of a surrounding `AND` / `OR` it gets one pair of parentheses, with no `ESCAPE` after them: `WHERE x LIKE ALL ('a', 'b') ESCAPE '#' OR y = 1` -> `WHERE (x LIKE 'a' ESCAPE '#' AND x LIKE 'b' ESCAPE '#') OR y = 1`.

Must be kept

- Snowflake to Snowflake: `<expr> LIKE ANY (...) ESCAPE '#'` round-trips as written.
- Expansion without `ESCAPE`: `SELECT a LIKE ANY ('x%', 'y%')` -> `SELECT a LIKE 'x%' OR a LIKE 'y%'`.
