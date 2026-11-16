Optimizer: columns of a Spark `LATERAL VIEW EXPLODE(...)` over an array of structs are qualified and typed incorrectly when the view alias equals the column alias

In Spark, `LATERAL VIEW EXPLODE(items) ci AS ci` names both the lateral view and its single output column `ci`. If `items` is an array of structs, `ci.name` is then a field access on the exploded struct value. `sqlglot.optimizer.qualify.qualify` and `sqlglot.optimizer.annotate_types.annotate_types` do not handle this: such references are not resolved against the exploded column and their types are not derived from the struct's fields.

Expected behaviour (read and write dialect `spark`, with `schema` passed to both `qualify` and `annotate_types`)

```python
from sqlglot import parse_one, optimizer
from sqlglot.optimizer.annotate_types import annotate_types

schema = {"my_table": {"items": "ARRAY<STRUCT<name STRING, age INT>>"}}
sql = "SELECT ci.name, ci.age FROM my_table LATERAL VIEW EXPLODE(items) ci AS ci"
expression = annotate_types(
    optimizer.qualify.qualify(parse_one(sql, read="spark"), schema=schema, dialect="spark"),
    schema=schema, dialect="spark",
)
expression.sql(dialect="spark")
```

must return

```
SELECT `ci`.`name` AS `name`, `ci`.`age` AS `age` FROM `my_table` AS `my_table` LATERAL VIEW EXPLODE(`my_table`.`items`) ci AS `ci`
```

and the two projections must be annotated with the types of the struct fields: `expression.selects[0].type` equals `exp.DataType.build("STRING", dialect="spark")` and `expression.selects[1].type` equals `exp.DataType.build("INT", dialect="spark")`.

The same must work when the lateral view is inside a correlated scalar subquery and the fields are used in an aggregate and in `WHERE`. With `schema = {"my_table": {"items": "ARRAY<STRUCT<amount FLOAT, type STRING>>"}}`,

```
SELECT (SELECT SUM(ci.amount) FROM my_table LATERAL VIEW EXPLODE(items) ci AS ci WHERE ci.type = 'promotion') AS total FROM my_table
```

becomes

```
SELECT (SELECT SUM(`ci`.`amount`) AS `_col_0` FROM `my_table` AS `my_table` LATERAL VIEW EXPLODE(`my_table`.`items`) ci AS `ci` WHERE `ci`.`type` = 'promotion') AS `total` FROM `my_table` AS `my_table`
```

and the type of the outer projection is `DOUBLE` (the Spark result type of `SUM` over a `FLOAT` field).

Existing qualification and annotation of `EXPLODE`, `UNNEST` and lateral views in other shapes must not change.
