DuckDB: support `NEAREST` joins (top-k distance / similarity joins)

DuckDB can join every row of the left side with its k nearest rows of the right side:

```sql
SELECT q.id, t.id FROM queries AS q JOIN items AS t NEAREST 2 BY DISTANCE ARRAY_DISTANCE(q.embedding, t.embedding)
SELECT a.id, b.id FROM a LEFT JOIN b APPROX NEAREST 1 BY SIMILARITY a.id * b.id
```

The DuckDB dialect cannot parse this. Add parsing, generation and optimizer support. Read and write dialect is `duckdb` unless stated otherwise.

1. Syntax

`<join> <table> [APPROX] NEAREST <count> BY {DISTANCE | SIMILARITY} <expression>`

- The clause follows the joined table (and its alias) and takes the place of an `ON` condition. It is accepted after `JOIN`, `INNER JOIN`, `LEFT JOIN` and `LEFT OUTER JOIN`; the join keywords are generated as they were written, as for other joins. The joined table may be a subquery, and further joins (ordinary or `NEAREST`), `WHERE`, `ORDER BY` may follow.
- `<count>` is a number, `<expression>` an arbitrary scalar expression.
- All of these round-trip unchanged:
  - `SELECT a.id, b.id FROM a JOIN b APPROX NEAREST 1 BY DISTANCE ABS(a.id - b.id)`
  - `SELECT a.id, b.id FROM a JOIN b NEAREST 1 BY DISTANCE ABS(a.id - b.id) JOIN c ON b.id = c.id WHERE a.id > 0 ORDER BY a.id`
  - `SELECT * FROM a JOIN b NEAREST 1 BY DISTANCE ABS(a.id - b.id) JOIN c NEAREST 2 BY DISTANCE ABS(b.id - c.id)`
  - `SELECT * FROM a LEFT JOIN (SELECT * FROM b WHERE id > 0) AS b NEAREST 1 BY DISTANCE ABS(a.id - b.id)`
- With `pretty=True` the clause stays on the line of its join: `SELECT a.id, b.id FROM a LEFT JOIN b NEAREST 1 BY DISTANCE ABS(a.id - b.id)` gives

  ```
  SELECT
    a.id,
    b.id
  FROM a
  LEFT JOIN b NEAREST 1 BY DISTANCE ABS(a.id - b.id)
  ```

2. `nearest` and `approx` stay usable as names

`NEAREST` starts the clause only when a number follows it, and `APPROX` only when `NEAREST` follows it. Otherwise they are ordinary identifiers, e.g. table aliases:

- `SELECT * FROM a nearest JOIN b approx ON nearest.id = approx.id` -> `SELECT * FROM a AS nearest JOIN b AS approx ON nearest.id = approx.id`
- `SELECT * FROM a JOIN b AS "nearest" NEAREST 1 BY DISTANCE ABS(a.id - "nearest".id)` round-trips.

3. Errors

A `ParseError` is raised when `BY` is missing (`... JOIN b NEAREST 1 DISTANCE ABS(a.id - b.id)`), when neither `DISTANCE` nor `SIMILARITY` follows `BY` (`... NEAREST 1 BY ABS(a.id - b.id)`), or when the expression is missing (`... NEAREST 1 BY DISTANCE`).

4. Other dialects

No other dialect supports the clause. Generating it for another dialect (for example `postgres`) reports it as unsupported: with `unsupported_level=ErrorLevel.RAISE` an `UnsupportedError` is raised.

5. Optimizer

The result of a `NEAREST` join depends on exactly which rows enter it, so the optimizer rules must not move anything across such a join. Each of the following rules must return a tree equal to its input for queries like the ones below:

- `sqlglot.optimizer.optimize_joins.optimize_joins`: does not reorder joins of a query that contains a `NEAREST` join and does not rewrite the `NEAREST` join itself;
- `sqlglot.optimizer.pushdown_predicates.pushdown_predicates`: pushes no predicate (from `WHERE` or from join conditions) in a `SELECT` that has a `NEAREST` join;
- `sqlglot.optimizer.eliminate_joins.eliminate_joins`: never removes a `NEAREST` join, not even when the joined side is unused;
- `sqlglot.optimizer.merge_subqueries.merge_subqueries`: does not merge a subquery when the outer query or the subquery has a `NEAREST` join.

Queries that must come back unchanged from all four rules (parsed with `dialect="duckdb"`, rule called as `rule(expression)`):

- `SELECT a.id, b.id FROM a LEFT JOIN b NEAREST 1 BY DISTANCE ABS(a.id - b.id)`
- `SELECT a.id, b.id FROM a JOIN b NEAREST 1 BY DISTANCE ABS(a.id - b.id) JOIN c ON a.id = c.id AND b.id = c.id WHERE b.id > 1`
- `SELECT a.id, b.id FROM a JOIN (SELECT id FROM b WHERE id > 1) AS b NEAREST 1 BY DISTANCE ABS(a.id - b.id)`
- `SELECT a.id FROM a JOIN (SELECT 1 AS id) AS b NEAREST 1 BY DISTANCE ABS(a.id)`
- `SELECT a.id, b.id FROM (SELECT id FROM a WHERE id > 1) AS a JOIN b APPROX NEAREST 2 BY SIMILARITY a.id * b.id WHERE b.id > 1`

Queries without `NEAREST` joins must be optimized exactly as before.

Interface contract (checked by the tests)

- The clause is represented by a new expression class `exp.Nearest`, attached to its `exp.Join` node (so that `tree.find(exp.Nearest)` finds it). Its arguments:
  - `this`: the distance / similarity expression;
  - `count`: the count, e.g. `exp.Literal.number(2)`;
  - `approximate`: `True` if `APPROX` was written, otherwise `False` (the key is always set by the parser; it must compare equal to a `bool`, not be `None`);
  - `similarity`: `True` for `BY SIMILARITY`, `False` for `BY DISTANCE` (always set as well).
