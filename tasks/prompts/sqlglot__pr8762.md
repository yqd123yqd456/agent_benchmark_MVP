Oracle: `JSON_VALUE` with a `RETURNING` clause fails to parse

```python
>>> import sqlglot
>>> sqlglot.parse_one("SELECT JSON_VALUE(doc, '$.a' RETURNING NUMBER) FROM t", read="oracle")
sqlglot.errors.ParseError: Expecting ). Line 1, Col: 38.
```

The same query parses in the postgres, mysql and trino dialects. Oracle documents the `RETURNING` clause and the `ON ERROR` / `ON EMPTY` clauses for `JSON_VALUE`.

Expected behaviour: in the Oracle dialect, `JSON_VALUE` accepts a `RETURNING <type>` clause and the `... ON ERROR` / `... ON EMPTY` clauses, and such statements round-trip unchanged (read and write dialect `oracle`), keeping Oracle type names as written. For example

- `SELECT JSON_VALUE(doc, '$.a' RETURNING NUMBER) FROM t` -> unchanged
- `SELECT JSON_VALUE(doc, '$.a' RETURNING NUMBER NULL ON ERROR) FROM t` -> unchanged

The plain form `JSON_VALUE(doc, '$.a')` must keep working.
