BigQuery qualify: struct column access fails when an unused CTE has the same name as the column

In BigQuery a struct column can be accessed like a table: `s.*` expands to the fields of the struct column `s`, and `s.a` reads one field. `sqlglot.optimizer.qualify.qualify` supports this, but it breaks when the query also defines a CTE with the same name as the struct column, even though the query does not select from that CTE.

```python
from sqlglot import parse_one
from sqlglot.optimizer.qualify import qualify

schema = {"t": {"id": "INT64", "s": "STRUCT<a INT64, b INT64>"}}
sql = "WITH s AS (SELECT 1 AS x) SELECT s.* FROM t"
qualify(parse_one(sql, dialect="bigquery"), schema=schema, dialect="bigquery").sql(dialect="bigquery")
# now:      OptimizeError: Column 'a' could not be resolved for table: 's'.
# expected: WITH `s` AS (SELECT 1 AS `x`) SELECT `t`.`s`.`a` AS `a`, `t`.`s`.`b` AS `b` FROM `t` AS `t`
```

Expected behaviour

- A name used as a column qualifier (`s.*`, `s.a`, in the projection or elsewhere in the query, e.g. in `WHERE`) refers to a table source only if that source is actually selected in the `FROM`/`JOIN` clauses of the query. A CTE that is merely defined, but not selected from, does not shadow a struct column of the same name: the reference is resolved as struct access on the table that owns the column, exactly as if the CTE were not defined. `WITH s AS (SELECT 1 AS x) SELECT s.a FROM t` gives ``WITH `s` AS (SELECT 1 AS `x`) SELECT `t`.`s`.`a` AS `a` FROM `t` AS `t` ``.
- When the CTE is selected from, it keeps precedence over the struct column, as today: `WITH s AS (SELECT 1 AS x) SELECT s.* FROM t, s` gives ``WITH `s` AS (SELECT 1 AS `x`) SELECT `s`.`x` AS `x` FROM `t` AS `t` CROSS JOIN `s` AS `s` ``.
- Queries without such a name collision are qualified as before.
