ON CONFLICT with an expression in the conflict target fails to parse (SQLite, PostgreSQL)

SQLite and PostgreSQL allow expressions, not only column names, in the conflict target of an upsert. sqlglot rejects them with `ParseError: Expecting )`:

```python
import sqlglot
sqlglot.parse_one(
    "INSERT INTO tbl (x, y) SELECT 1, 'a' WHERE TRUE "
    "ON CONFLICT(x, LOWER(y)) DO UPDATE SET y = excluded.y",
    read="sqlite",
)
```

Expected behaviour

In `ON CONFLICT(...)`, each entry of the conflict target may be an arbitrary expression (a function call, a `CASE ... END` expression, and so on), optionally followed by `COLLATE <collation>` and/or `ASC` / `DESC`, as in an index definition. Such statements must parse in both the `sqlite` and `postgres` dialects and be generated back unchanged; for instance these round-trip exactly:

```
INSERT INTO tbl (x, y) SELECT 1, 'a' WHERE TRUE ON CONFLICT(x, LOWER(y)) DO UPDATE SET y = excluded.y
INSERT INTO tbl (x, y) VALUES (1, 'a') ON CONFLICT(x, LOWER(y) COLLATE NOCASE ASC, y DESC) DO NOTHING
```

Generated spelling: no space between `CONFLICT` and `(`; explicit `COLLATE` / `ASC` / `DESC` kept as written.

Everything that already works must keep its output: plain column lists, a `WHERE` predicate after the conflict target (`ON CONFLICT(x) WHERE x > 0 DO UPDATE SET ...`), `ON CONFLICT DO NOTHING` without a target, and `ON CONFLICT ON CONSTRAINT name`.
