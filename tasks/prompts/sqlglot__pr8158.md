Executor: `ORDER BY` ignores NULL placement and fails for `DESC` on nullable columns

The Python executor (`sqlglot.executor.execute`) does not honour where NULLs are supposed to go when sorting. NULLs always end up last in ascending order, even with an explicit `NULLS FIRST`, and descending order over a column that contains NULL raises a `TypeError` (wrapped in `ExecuteError`).

```python
from sqlglot.executor import execute

schema = {"t": {"a": "INT"}}
tables = {"t": [{"a": 1}, {"a": None}, {"a": 3}, {"a": None}]}

execute("SELECT a FROM t ORDER BY a NULLS FIRST", schema=schema, tables=tables).rows
# [(1,), (3,), (None,), (None,)]; expected: [(None,), (None,), (1,), (3,)]

execute("SELECT a FROM t ORDER BY a DESC NULLS LAST", schema=schema, tables=tables).rows
# ExecuteError (TypeError); expected: [(3,), (1,), (None,), (None,)]
```

Expected behaviour

- An explicit `NULLS FIRST` / `NULLS LAST` decides where the NULLs go, for `ASC` and `DESC` alike and in every dialect; the non-NULL values are ordered in the requested direction.
- Without an explicit clause the placement follows the default of the dialect the query is parsed with (the `dialect` argument of `execute`), which does not depend on the sort direction in the same way everywhere:
  - `postgres`: NULLs last for `ASC`, first for `DESC`;
  - `mysql` (and sqlglot's default dialect): NULLs first for `ASC`, last for `DESC`;
  - `duckdb`: NULLs last for both `ASC` and `DESC`.
- Several NULLs in the sorted column must not cause an error.
- Ordering of columns without NULLs is unchanged.
