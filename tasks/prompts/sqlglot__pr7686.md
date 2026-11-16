Optimizer: projection pruning removes unused set-returning projections and changes the number of rows

`sqlglot.optimizer.pushdown_projections.pushdown_projections` removes every projection of a subquery or CTE that the outer query does not reference. That is wrong when the projection contains a set-returning (table-generating) function: such a function multiplies the rows of the whole subquery, so removing it changes how many rows the query returns even though the column itself is never read.

```python
from sqlglot import parse_one
from sqlglot.optimizer.pushdown_projections import pushdown_projections

sql = "SELECT t.d AS d FROM (SELECT EXPLODE(w.e) AS col, w.d AS d FROM w AS w) AS t"
pushdown_projections(parse_one(sql)).sql()
# actual:   SELECT t.d AS d FROM (SELECT w.d AS d FROM w AS w) AS t
# expected: SELECT t.d AS d FROM (SELECT EXPLODE(w.e) AS col, w.d AS d FROM w AS w) AS t
```

Expected behaviour

- An otherwise unused projection is kept, unchanged and in its original position, when its expression contains a set-returning function: `EXPLODE`, `POSEXPLODE` (and their `_OUTER` variants), `INLINE` or `UNNEST` used as a projection. This holds wherever the function occurs in the projection's expression, and for derived tables as well as CTEs. For example `SELECT t.d AS d FROM (SELECT w.d AS d, INLINE(w.e) AS col FROM w AS w) AS t` is returned unchanged.
- Other unused projections of the same query are still removed: in `WITH t AS (SELECT w.d AS d, COALESCE(POSEXPLODE(w.e), 0) AS p, w.e AS e FROM w AS w) SELECT t.d AS d FROM t AS t` only `w.e AS e` is dropped.
- Projections that do not change the number of rows stay prunable, in particular window functions: `SELECT t.d AS d FROM (SELECT w.d AS d, ROW_NUMBER() OVER (PARTITION BY w.e ORDER BY w.d) AS rn FROM w AS w) AS t` still becomes `SELECT t.d AS d FROM (SELECT w.d AS d FROM w AS w) AS t`.
- All other behaviour of the rule (which columns count as used, handling of column alias lists, `SELECT *`, set operations, the placeholder projection for an otherwise empty select list) is unchanged.
