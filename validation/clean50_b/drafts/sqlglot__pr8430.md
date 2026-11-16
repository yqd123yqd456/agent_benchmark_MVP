Qualify: unqualified column in a SEMI/ANTI join condition is bound to a table that is joined later

When the `ON` condition of a `SEMI JOIN` or `ANTI JOIN` contains an unqualified column, column qualification (`sqlglot.optimizer.qualify.qualify`, `sqlglot.optimizer.qualify_columns.qualify_columns`) can attach it to a table that is only joined further to the right in the query. The resulting SQL is invalid, because that table is not in scope yet.

```python
from sqlglot import parse_one
from sqlglot.optimizer.qualify import qualify

schema = {"x": {"a": "int", "b": "int", "d": "date"}, "z": {"b": "int", "c": "int", "d": "date"}}
sql = "SELECT z.b FROM z AS z ANTI JOIN x AS x ON a > 0 LEFT JOIN x AS x1 ON TRUE"
qualify(parse_one(sql), schema=schema, identify=False).sql()
# actual:   SELECT z.b AS b FROM z AS z ANTI JOIN x AS x ON x1.a > 0 LEFT JOIN x AS x1 ON TRUE
# expected: SELECT z.b AS b FROM z AS z ANTI JOIN x AS x ON x.a > 0 LEFT JOIN x AS x1 ON TRUE
```

Expected behaviour

- An unqualified column in the `ON` condition of a `SEMI` or `ANTI` join is resolved only against the sources that are visible there: the sources that precede the join in the `FROM` clause and the join's own right-hand source. A source that is joined later is never a candidate, even if it has a column of that name or is another alias of the same table.
- The join's own source can be a table, an aliased table (self joins: the alias of this join is used, not the alias of a later join of the same table) or a derived table (`ANTI JOIN (SELECT a FROM x) AS m ON a > 0 JOIN (SELECT a FROM x) AS n ON TRUE` gives `m.a`).
- If the column exists in more than one visible source, i.e. in an earlier source and in the join's own source, the reference is ambiguous, as it already is for an ordinary join: qualification must fail with `sqlglot.errors.OptimizeError` (raised by `qualify`, or by `validate_qualify_columns` after `qualify_columns`) instead of silently picking one of them. Example with `y(b, c)`, `z(b, c)`, `w(d, e)`: `SELECT w.d FROM w JOIN y ON TRUE SEMI JOIN z ON c > 0`.
- Unchanged: the right-hand source of a `SEMI`/`ANTI` join is not visible to later joins. In `SELECT x.a FROM x ANTI JOIN y ON x.b = y.b JOIN z ON c > 0` the column `c` is `z.c`, although `y` has a column `c` as well. Ordinary joins keep their behaviour, including the ambiguity error for `SELECT w.d FROM w JOIN y ON TRUE JOIN z ON c > 0`.
