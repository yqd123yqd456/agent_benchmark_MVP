Optimizer: infinite recursion when qualifying a lateral over an unqualified column of a table missing from the schema

`sqlglot.optimizer.qualify.qualify` (and therefore `sqlglot.optimizer.optimize`) never returns for a query that flattens/explodes an unqualified column in a lateral, when the table the column would have to come from is not described by the schema. In pure Python it ends in `RecursionError: maximum recursion depth exceeded`; with the compiled build the process crashes.

```python
import sqlglot
from sqlglot.optimizer.qualify import qualify

sql = "SELECT f.value AS v FROM my_db.raw.events, LATERAL FLATTEN(items) AS f"
schema = {"my_db": {"other": {"some_view": {"v": "VARIANT"}}}}

qualify(sqlglot.parse_one(sql, read="snowflake"), dialect="snowflake", schema=schema)
# now: RecursionError
```

Expected behaviour

- The call must terminate. `items` cannot be attributed to any source (the schema has no columns for `my_db.raw.events`), so this is reported in the same way as any other unresolvable column: `sqlglot.errors.OptimizeError` whose message starts with `Column 'ITEMS' could not be resolved` (the column name is shown as normalized by the dialect, hence upper case for Snowflake). `SELECT items FROM my_db.raw.events` with the same schema already fails with exactly this message.
- The same holds for other dialects and lateral forms, e.g. Spark `SELECT name FROM my_table LATERAL VIEW EXPLODE(items) ci AS ci` when the schema does not contain `my_table`: an `OptimizeError` about an unresolved column, not a `RecursionError`.
- Queries that can be resolved are unaffected. In particular an unqualified struct field is still attributed to the lateral that exposes it: with the schema `{"my_table": {"items": "ARRAY<STRUCT<name STRING, age INT>>"}}` the Spark query above qualifies to ``SELECT `ci`.`name` AS `name` FROM `my_table` AS `my_table` LATERAL VIEW EXPLODE(`my_table`.`items`) ci AS `ci` ``.
