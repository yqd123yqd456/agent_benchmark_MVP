Executor: `IN` / `= ANY` with a subquery that has no `FROM` fails

The Python executor (`sqlglot.executor.execute`) cannot run a query whose `IN (...)` or `= ANY (...)` predicate contains a subquery without a `FROM` clause.

```python
from sqlglot.executor import execute

tables = {"t": [{"a": 3}, {"a": 4}, {"a": None}, {"a": 5}]}
execute("SELECT t.a FROM t WHERE t.a IN (SELECT 3)", tables=tables).rows
# actual: sqlglot.errors.ExecuteError (list index out of range)
# expected: [(3,)]
```

Expected behaviour

- Such queries execute and return the rows of the outer table whose value is equal to a value produced by the subquery, as in any SQL engine. The rows come back in the order of the outer table, and rows whose value is NULL are not returned.
- This holds for a constant (`SELECT 3`) as well as for a computed expression (`SELECT 2 + 2` selects the row with `a = 4`).
- `= ANY (subquery)` behaves like `IN (subquery)`: `t.a = ANY (SELECT 5)` currently fails in the same way and must return `[(5,)]`.
- Queries that already work are unchanged, for example a set operation of table-less selects as the subquery (`t.a IN (SELECT 3 UNION SELECT 5)` returns `[(3,), (5,)]`), `IN` with a literal list, `IN` with a subquery that reads from a table, and a top-level `SELECT` without `FROM`.
