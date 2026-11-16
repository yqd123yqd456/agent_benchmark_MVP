Executor: `DISTINCT` inside aggregate functions is ignored

The Python executor (`sqlglot.executor.execute`) computes `COUNT(DISTINCT ...)` and `SUM(DISTINCT ...)` as if `DISTINCT` were not there.

```python
from sqlglot.executor import execute

rows = [{"a": "x", "v": 1}, {"a": "x", "v": 1}, {"a": "x", "v": 2}, {"a": "y", "v": None}]
schema = {"t": {"a": "VARCHAR", "v": "INT"}}
execute("SELECT COUNT(DISTINCT v) AS c FROM t", schema=schema, tables={"t": rows}).rows
# expected: [(2,)]
```

Expected behaviour (standard SQL semantics)

- `COUNT(DISTINCT v)` counts the distinct non-NULL values of `v`; `SUM(DISTINCT v)` sums each distinct non-NULL value once (3 for the table above).
- With `GROUP BY` the de-duplication is per group; a group whose values are all NULL has a distinct count of 0: `SELECT a, COUNT(DISTINCT v) AS c FROM t GROUP BY a` returns the rows `("x", 2)` and `("y", 0)`.
- `COUNT(DISTINCT a, b)` with several arguments counts the distinct combinations in which no argument is NULL. For the rows `("x", 1)`, `("x", 1)`, `("x", 2)`, `(NULL, 1)`, `("y", NULL)` the result is 2.
- Aggregates without `DISTINCT` are unchanged: for the table above `COUNT(v)` is 3 and `COUNT(*)` is 4.
