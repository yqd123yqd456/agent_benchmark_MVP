Optimizer: in Postgres, a column of an outer query takes precedence over a same-named table alias of the subquery

Postgres lets a table alias be used like a column (a whole-row reference). When an unqualified name in a subquery matches both a table alias of that subquery and a column of an outer query, Postgres resolves it to the outer column:

```sql
SELECT (SELECT x FROM (SELECT 1 AS y) AS x) AS v FROM (SELECT 2 AS x) AS t
```

Here the inner `x` is the outer column `t.x` (the query returns 2), not the row of the inner table `x`. `sqlglot.optimizer.qualify.qualify` currently always treats such a name as the whole-row reference.

All examples use

```python
from sqlglot import parse_one, optimizer
optimizer.qualify.qualify(parse_one(sql, read="postgres"), dialect="postgres", identify=False).sql("postgres")
```

Required behaviour (dialect `postgres` only)

For an unqualified name that matches a table alias of the query it is written in (and no column of that query's sources), look for a column with that name in the sources of the enclosing queries, nearest query first, considering only the sources that are visible from the place where the subquery is written. If exactly such a visible outer column is found, qualify the name with that source's alias (`x` becomes `t.x`). If none is found, keep today's behaviour: the name stays an unqualified whole-row reference (`SELECT x AS x FROM ... AS x`).

Which sources of an enclosing query are visible:

1. A subquery in the `SELECT` list or `WHERE` clause sees all sources of that query's `FROM` clause.
2. A subquery in a `JOIN ... ON` condition sees only the two operands of that join: everything joined before it in the same join group, and the joined source itself. If an operand is a parenthesized join, the sources inside the parentheses are included. It does not see
   - sources joined later in the `FROM` clause (they also cannot make the name ambiguous);
   - earlier comma-separated `FROM` items (a comma starts a new join group);
   - for a join inside parentheses, sources outside those parentheses.
3. A `LATERAL` subquery sees only the `FROM` items written before it, not itself and not later items.
4. A derived table without `LATERAL` sees none of its sibling `FROM` items.

In cases 2 to 4, when no visible source at that level has the column, the search continues in the next enclosing query in the same way. Subqueries nested inside a subquery inherit the position of the outermost one (a scalar subquery nested in a `JOIN ... ON` subquery has the visibility of that `ON` condition).

Shadowing: the qualified reference must still mean the outer source. If a source with the same alias as the outer source exists in the query where the name is written, or in any query between that query and the one owning the outer source, qualifying would bind to the wrong table; the name is then left unchanged. Aliases in sibling subqueries that do not enclose the name do not count.

Examples

- `SELECT (SELECT x FROM (SELECT 1 AS y) AS x) AS v FROM (SELECT 2 AS x) AS t` -> `SELECT (SELECT t.x AS x FROM (SELECT 1 AS y) AS x) AS v FROM (SELECT 2 AS x) AS t`
- later source ignored, earlier join operand used: `SELECT t.y FROM (SELECT 1 AS y) AS t JOIN (SELECT 2 AS x) AS "U" ON (SELECT x FROM (SELECT 4 AS y) AS x) = 2 JOIN (SELECT 3 AS x) AS v ON TRUE` -> `SELECT t.y AS y FROM (SELECT 1 AS y) AS t JOIN (SELECT 2 AS x) AS "U" ON (SELECT "U".x AS x FROM (SELECT 4 AS y) AS x) = 2 JOIN (SELECT 3 AS x) AS v ON TRUE`
- source outside the parentheses ignored: `SELECT 1 AS v FROM (SELECT 2 AS x) AS t JOIN ((SELECT 3 AS z) AS u JOIN (SELECT 4 AS x) AS w ON (SELECT x FROM (SELECT 1 AS y) AS x) = 4) ON TRUE` -> the inner projection becomes `w.x AS x`
- preceding comma item not visible from `ON`: `SELECT 1 AS v FROM (SELECT 2 AS x) AS t, (SELECT 3 AS z) AS u JOIN (SELECT 4 AS w) AS w ON EXISTS (SELECT x FROM (SELECT 1 AS y) AS x)` -> `SELECT 1 AS v FROM (SELECT 2 AS x) AS t, (SELECT 3 AS z) AS u JOIN (SELECT 4 AS w) AS w ON EXISTS(SELECT x AS x FROM (SELECT 1 AS y) AS x)`
- `LATERAL`: `SELECT s.x AS x FROM (SELECT 2 AS x) AS t, LATERAL (SELECT x FROM (SELECT 1 AS y) AS x) AS s` -> `SELECT s.x AS x FROM (SELECT 2 AS x) AS t, LATERAL (SELECT t.x AS x FROM (SELECT 1 AS y) AS x) AS s`
- shadowed by an equal alias: `SELECT (SELECT x FROM (SELECT 1 AS y) AS x) AS v FROM (SELECT 2 AS x) AS x` -> `SELECT (SELECT x AS x FROM (SELECT 1 AS y) AS x) AS v FROM (SELECT 2 AS x) AS x`
- sibling alias does not shadow: `SELECT (SELECT (SELECT x) + (SELECT t.y FROM (SELECT 1 AS y) AS t) FROM (SELECT 3 AS z) AS x) FROM (SELECT 2 AS x) AS t` -> `SELECT (SELECT (SELECT t.x AS x) + (SELECT t.y AS y FROM (SELECT 1 AS y) AS t) AS _col_0 FROM (SELECT 3 AS z) AS x) AS _col_0 FROM (SELECT 2 AS x) AS t`

Other dialects keep resolving the name to the inner table alias. With `duckdb` as read and write dialect, the first query still gives `SELECT (SELECT x AS x FROM (SELECT 1 AS y) AS x) AS v FROM (SELECT 2 AS x) AS t`.
