Executor: `OFFSET` is ignored

The Python executor (`sqlglot.executor.execute`) honours `LIMIT` but ignores `OFFSET`: rows are always returned from the start of the result.

```python
from sqlglot.executor import execute

schema = {"t": {"v": "int"}}
tables = {"t": [{"v": v} for v in (4, 2, 6, 1, 5, 3)]}
execute("SELECT v FROM t ORDER BY v LIMIT 2 OFFSET 1", schema, tables=tables).rows
# actual: [(1,), (2,)]      expected: [(2,), (3,)]
execute("SELECT v FROM t ORDER BY v OFFSET 4", schema, tables=tables).rows
# actual: all six rows      expected: [(5,), (6,)]
```

Expected behaviour (standard SQL, as in DuckDB or PostgreSQL)

- `OFFSET n` removes the first `n` rows of the query result; `LIMIT m` then keeps at most `m` of the remaining rows. `OFFSET` works with and without `LIMIT`, and with and without `ORDER BY`.
- `OFFSET` and `LIMIT` are applied last, to the complete result of the query: after `WHERE`, after `GROUP BY` and `HAVING`, after `ORDER BY`, and to the combined result of a set operation such as `SELECT ... UNION ALL SELECT ... ORDER BY ... LIMIT 3 OFFSET 2`.
- An offset that is greater than or equal to the number of result rows gives an empty result, e.g. `... ORDER BY v LIMIT 2 OFFSET 10` above, or `SELECT COUNT(*) AS c FROM t LIMIT 1 OFFSET 1` (the aggregate produces one row, which is skipped).
- Without `ORDER BY` the order of the rows is not specified, but the number of returned rows must be exact (`SELECT v FROM t OFFSET 2` returns 4 of the 6 rows) and every returned row must be a row of the full result.
- `HAVING` must be evaluated on all groups before rows are skipped or limited. This also has to be right when there is only a `LIMIT`: with the values `1, 2, 2, 3, 4, 4` in `g.v`, `SELECT v, COUNT(*) AS c FROM g GROUP BY v HAVING COUNT(*) > 1 LIMIT 2` returns both qualifying groups `(2, 2)` and `(4, 2)`; currently it returns fewer rows because grouping stops before `HAVING` is applied.
- Queries without `OFFSET` otherwise return what they return today.
