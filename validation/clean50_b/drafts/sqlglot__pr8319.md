Executor: `FIRST` aggregate is not implemented

`FIRST(x)` is parsed for Hive/Spark, but the Python executor (`sqlglot.executor.execute`) cannot evaluate it: the query fails with an `ExecuteError` ("name 'FIRST' is not defined").

```python
from sqlglot.executor import execute

tables = {"t": [{"g": 1, "a": 5}, {"g": 1, "a": 1}, {"g": 2, "a": 3}]}
execute("SELECT FIRST(a) FROM t", tables=tables, dialect="hive").rows
# expected: [(5,)]
```

Expected behaviour

- `FIRST(x)` is an aggregate that returns the value of `x` in the first row of its input, in the order in which the executor reads the rows (for a plain table scan: the order of the rows in the table).
- With `GROUP BY` it returns the first value of each group: `SELECT g, FIRST(a) FROM t GROUP BY g` on the table above returns the rows `(1, 5)` and `(2, 3)`.
- NULLs are not skipped (this is DuckDB's `first()`, not `any_value()`): if the first row's value is NULL, the result is NULL.
- Other aggregates are unchanged.
