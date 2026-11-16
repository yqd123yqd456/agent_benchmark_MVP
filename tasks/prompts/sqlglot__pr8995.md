Optimizer: `merge_subqueries` changes query results when it merges a subquery on the null-supplying side of an outer join

`sqlglot.optimizer.merge_subqueries.merge_subqueries` inlines derived tables and CTEs into the outer query. When the subquery is on the side of an outer join that is filled with NULLs for unmatched rows, inlining a projection that is not NULL for NULL inputs changes the result:

```sql
SELECT x.a, q.c FROM x LEFT JOIN (SELECT y.b, 1 AS c FROM y) AS q ON x.a = q.b
```

For a row of `x` without a match, `q.c` is NULL. After merging, the query selects the constant `1` for that row.

All examples below use this pipeline and schema (the outputs are what `.sql()` returns):

```python
from sqlglot import optimizer

schema = {"x": {"a": "INT", "b": "INT"}, "y": {"b": "INT", "c": "INT"}}
rules = [optimizer.qualify_tables.qualify_tables, optimizer.qualify_columns.qualify_columns,
         optimizer.merge_subqueries.merge_subqueries]
optimizer.optimize(sql, schema=schema, rules=rules).sql()
```

Required policy

A derived table or CTE reference must be left unmerged when both conditions hold:

1. It is null-supplied by an outer join of the query it is used in. That is the case when
   - it is the joined (right-hand) source of a `LEFT` or `FULL` join; or
   - a `RIGHT` or `FULL` join appears later in the same `FROM` clause than it (it is the `FROM` source or an earlier joined source); or
   - it is inside a parenthesized join, `( a JOIN b ... )`, and either of the two rules above applies to it inside the parentheses or applies to the parenthesized group as a whole in the enclosing `FROM` clause.

   A `RIGHT` join that comes before the subquery does not null-supply it, and the preserved side of a join (the left source of a `LEFT` join, the joined source of a `RIGHT` join) is not null-supplied.

2. The outer query references (anywhere, including `WHERE`) at least one projection of the subquery that is not provably NULL-propagating. Projections that the outer query does not reference are ignored.

A projection is provably NULL-propagating only if it is one of the following (aliases and parentheses are looked through):

- the literal `NULL`;
- a column of one of the subquery's own sources;
- a `CAST` or a unary operator (`-e`, `NOT e`, ...) applied to a NULL-propagating expression;
- a plain field access `e.name` whose base `e` is NULL-propagating (`t.s.a`, `t.s.n.a`);
- a binary operator (arithmetic, bitwise, ordinary comparison such as `=`) with at least one NULL-propagating operand.

Everything else is treated as possibly non-NULL and blocks the merge: constants, every function call (`COALESCE`, `CONCAT`, `GREATEST`, `POWER`, `NULLIF`, ...), `CASE`, `AND`/`OR`, `IS ...`, the null-safe comparisons `IS [NOT] DISTINCT FROM`, `MATCH`, string concatenation with `||`, and a field access on something that is not NULL-propagating, e.g. `(STRUCT(1 AS a, y.c AS b)).a`. The check is deliberately conservative: `COALESCE(y.c, 0) + 1` blocks the merge because neither operand is provably NULL-propagating.

Examples

Not merged (only qualified):

- `SELECT x.a, q.c FROM x LEFT JOIN (SELECT y.b, 1 AS c FROM y) AS q ON x.a = q.b` -> `SELECT x.a AS a, q.c AS c FROM x AS x LEFT JOIN (SELECT y.b AS b, 1 AS c FROM y AS y) AS q ON x.a = q.b`
- `SELECT q.c FROM x JOIN (SELECT y.b, 1 AS c FROM y) AS q ON x.a = q.b RIGHT JOIN y AS r ON x.a = r.b` -> `SELECT q.c AS c FROM x AS x JOIN (SELECT y.b AS b, 1 AS c FROM y AS y) AS q ON x.a = q.b RIGHT JOIN y AS r ON x.a = r.b`
- `WITH cte AS (SELECT y.b, 1 AS c FROM y) SELECT x.a, q.c FROM x LEFT JOIN (y AS r JOIN cte AS q ON r.b = q.b) ON x.a = r.b` -> `WITH cte AS (SELECT y.b AS b, 1 AS c FROM y AS y) SELECT x.a AS a, q.c AS c FROM x AS x LEFT JOIN (y AS r JOIN cte AS q ON r.b = q.b) ON x.a = r.b`

Still merged:

- `SELECT x.a, q.b FROM x LEFT JOIN (SELECT y.b, 1 AS c FROM y) AS q ON x.a = q.b` -> `SELECT x.a AS a, y.b AS b FROM x AS x LEFT JOIN y AS y ON x.a = y.b` (the constant is not referenced)
- `SELECT x.a, q.c FROM x LEFT JOIN (SELECT y.b, 1 - y.c AS c FROM y) AS q ON x.a = q.b` -> `SELECT x.a AS a, 1 - y.c AS c FROM x AS x LEFT JOIN y AS y ON x.a = y.b`
- `SELECT q.c FROM x RIGHT JOIN y AS r ON x.a = r.b JOIN (SELECT y.b, 1 AS c FROM y) AS q ON r.b = q.b` -> `SELECT 1 AS c FROM x AS x RIGHT JOIN y AS r ON x.a = r.b JOIN y AS y ON r.b = y.b`

Merges that do not involve a null-supplied subquery (inner joins, preserved sides) must keep working as before. The full default pipeline, `optimizer.optimize(sql, schema=..., dialect=...)`, must likewise return a query with the same results as its input for such outer joins.
