T-SQL to PostgreSQL: `CROSS APPLY` / `OUTER APPLY` become lateral joins without the required `ON TRUE`

When T-SQL is transpiled to PostgreSQL, `CROSS APPLY` is written as `INNER JOIN LATERAL` and `OUTER APPLY` as `LEFT JOIN LATERAL`. PostgreSQL requires a join condition there, but sqlglot emits none, so the server rejects the statement:

```python
import sqlglot
sqlglot.transpile("SELECT x.a, t.v FROM x OUTER APPLY (SELECT v FROM t) AS t(v)", read="tsql", write="postgres")[0]
# actual:   SELECT x.a, t.v FROM x LEFT JOIN LATERAL (SELECT v FROM t) AS t(v)
# expected: SELECT x.a, t.v FROM x LEFT JOIN LATERAL (SELECT v FROM t) AS t(v) ON TRUE
```

Expected behaviour

In PostgreSQL output, every lateral join that comes from a `CROSS APPLY` or an `OUTER APPLY` is followed by ` ON TRUE`, placed directly after the alias (and its column list) of the applied item. Nothing else changes. This applies to both a subquery and a table-valued function call as the applied item, and to each `APPLY` separately when a query has several.

- `SELECT t.x, y.z FROM x CROSS APPLY tvfTest(t.x) y(z)` -> `SELECT t.x, y.z FROM x INNER JOIN LATERAL TVFTEST(t.x) AS y(z) ON TRUE`

Unchanged behaviour

- Other target dialects (for example Spark and T-SQL itself) produce the same output as before.
- PostgreSQL lateral joins not written as `APPLY` get no extra condition: `CROSS JOIN LATERAL ...` round-trips unchanged.
