Optimizer: a SEMI / ANTI JOIN alias that matches a column name is rewritten to a struct field lookup

When the right-hand side of a `SEMI JOIN` or `ANTI JOIN` has an alias that is also the name of a column of another table in the query, column qualification (`sqlglot.optimizer.qualify.qualify`, and therefore `sqlglot.optimizer.optimize`) treats `alias.col` in the join's `ON` clause as a field access on that column. If the column is a struct, the query silently returns different rows; if it is a scalar, the engine rejects the query.

```python
from sqlglot import parse_one
from sqlglot.optimizer.qualify import qualify

schema = {"t1": {"id": "INT", "k": "INT", "s": "STRUCT(k INT)"}, "t2": {"k": "INT"}}
sql = "SELECT t1.id FROM t1 SEMI JOIN t2 AS s ON t1.k = s.k"
qualify(parse_one(sql, read="duckdb"), schema=schema, dialect="duckdb", quote_identifiers=False).sql("duckdb")
# actual:   SELECT t1.id AS id FROM t1 AS t1 SEMI JOIN t2 AS s ON t1.k = t1.s.k
# expected: SELECT t1.id AS id FROM t1 AS t1 SEMI JOIN t2 AS s ON t1.k = s.k
```

Expected behaviour

- Inside the `ON` clause of a `SEMI` or `ANTI` join, a reference whose first part is that join's own alias (or table name) refers to the join's right-hand source whenever that source has a column with the referenced name, or when its columns are not known. This holds for every kind of right-hand source (table, derived table, CTE) and for longer paths: with `t2.payload` being a struct, `... ANTI JOIN (SELECT DISTINCT * FROM t2) AS s ON t1.k = s.payload.k` keeps `s.payload.k` (a field of the column `s.payload`), also when `payload` happens to be the name of another source in the query.
- A column alias list on the join source defines its column names: in `t1 SEMI JOIN t2 AS s(v) ON t1.k = s.v`, `s.v` is the column of the join source, even if `t1.s` is a struct with a field `v`.
- The existing struct fallback is kept when the right-hand source's columns are known and none has the referenced name: for `... AS t(id, k, s) SEMI JOIN (VALUES (1)) AS s(v) ON t.k = s.k`, `s.k` is still rewritten to `t.s.k` (likewise for nested paths such as `s.payload.k` -> `t.s.payload.k`).
- The alias of a `SEMI` / `ANTI` join is visible only in that join's own `ON` clause. Everywhere else in the query (projections, `WHERE`, the `ON` clauses of earlier or later joins, including another `SEMI` / `ANTI` join) `s.k` keeps its current meaning, i.e. a field of the struct column `s`:

```python
sql = "SELECT s.k FROM (VALUES (1, 10, {'k': 10})) AS t(id, k, s) SEMI JOIN (VALUES (20)) AS s(k) ON t.k = s.k WHERE s.k > 0"
qualify(parse_one(sql, read="duckdb"), dialect="duckdb", quote_identifiers=False).sql("duckdb")
# expected: SELECT t.s.k AS k FROM (VALUES (1, 10, {'k': 10})) AS t(id, k, s) SEMI JOIN (VALUES (20)) AS s(k) ON t.k = s.k WHERE t.s.k > 0
```

- Qualification of other joins and of queries without `SEMI` / `ANTI` joins is unchanged. The qualified or optimized query must return the same rows as the original one when executed (for the first example with `t2` containing `k = 20`, the `SEMI` join returns the `t1` row with `k = 20` and the `ANTI` join the others).
