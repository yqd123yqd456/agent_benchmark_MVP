StarRocks: `TABLE(GENERATE_SERIES(...))` is not understood by the parser and the optimizer

StarRocks exposes table functions through `TABLE(<function call>)`, for example `SELECT generate_series FROM TABLE(generate_series(0, 8000))`. `GENERATE_SERIES` returns one column that is named `generate_series`; a table alias without a column list (`AS t`) does not rename that column.

Today the StarRocks dialect parses `TABLE(...)` as an unknown function, so the optimizer does not know which columns the source produces. Column qualification, and therefore lineage, fails for queries that select `generate_series` from it (`OptimizeError`).

Expected behaviour (dialect `starrocks`)

1. Parsing. `TABLE(<function call>)` in a `FROM` clause is parsed as a table-function source; the function inside is parsed as the normal function expression. An alias with or without a column list may follow. These statements round-trip unchanged:

- `SELECT * FROM TABLE(GENERATE_SERIES(0, 10))`
- `SELECT generate_series FROM TABLE(GENERATE_SERIES(0, 10, 2)) AS t`
- `SELECT x FROM TABLE(GENERATE_SERIES(0, 10)) AS t(x)`
- `SELECT * FROM t, GENERATE_SERIES(t.s, t.e)` (the function without `TABLE(...)` keeps working)

2. Table qualification. `sqlglot.optimizer.qualify_tables.qualify_tables(expression, dialect="starrocks")` adds the default column name to the alias of `TABLE(GENERATE_SERIES(...))` when the alias has no column list, and adds a generated table alias when there is none (as it already does for other table functions). An explicit column list is kept:

- `SELECT generate_series FROM TABLE(GENERATE_SERIES(0, 10))` -> `SELECT generate_series FROM TABLE(GENERATE_SERIES(0, 10)) AS _0(generate_series)`
- `SELECT generate_series FROM TABLE(GENERATE_SERIES(0, 10)) AS t` -> `SELECT generate_series FROM TABLE(GENERATE_SERIES(0, 10)) AS t(generate_series)`
- `SELECT g FROM TABLE(GENERATE_SERIES(0, 10)) AS t(g)` -> unchanged

3. Lineage. With the above, column lineage works through such a source:

```python
from sqlglot.lineage import lineage

sql = """
WITH t AS (
  SELECT p.user_id, gs.n AS to_deposit_days
  FROM tbl1 AS p
  CROSS JOIN (SELECT generate_series AS n FROM TABLE(generate_series(0, 8000))) AS gs
),
t2 AS (SELECT t.* FROM t)
SELECT user_id, to_deposit_days FROM t2
"""
node = lineage("to_deposit_days", sql, schema={"tbl1": {"user_id": "BIGINT"}},
               dialect="starrocks", expand_stars=True, validate_qualify_columns=True)
leaf = node.downstream[0].downstream[0].downstream[0].downstream[0]
leaf.name                      # "_0.generate_series"
leaf.source.sql("starrocks")   # "TABLE(GENERATE_SERIES(0, 8000)) AS _0(generate_series)"
```

Must be kept

Other dialects are not to change: Snowflake's `TABLE(...)` sources (for example `SELECT * FROM TABLE(FLATTEN(x)) AS t`) keep their current tree and output, and the existing qualification of table functions in other dialects (for example Postgres `SELECT g FROM GENERATE_SERIES(1, 2)` -> `SELECT g FROM GENERATE_SERIES(1, 2) AS _0(generate_series)`) is unchanged.

Interface contract (checked by the tests)

- For `SELECT * FROM TABLE(GENERATE_SERIES(0, 10))` read with `starrocks`, `select.args["from_"].this` is an `exp.TableFromRows` (not an `exp.Table` wrapping it) whose `this` is an `exp.GenerateSeries`. A following alias is stored on the `exp.TableFromRows` node itself (`args["alias"]`, an `exp.TableAlias`), the same shape the Snowflake dialect already produces for `TABLE(...)`.
