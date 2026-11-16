Optimizer: `qualify` rejects references to the output columns of a `PIVOT`/`UNPIVOT` over a CTE

When a CTE is pivoted or unpivoted and the result is given an alias, columns qualified with that alias are validated against the columns of the CTE before the operator instead of the columns the operator produces. A reference to a column that the operator creates fails:

```python
from sqlglot import parse_one
from sqlglot.optimizer.qualify import qualify

qualify(parse_one(
    "WITH cte AS (SELECT 1 AS a, 2 AS b, 3 AS c) "
    "SELECT u.val, u.name FROM cte UNPIVOT(val FOR name IN (a, b, c)) AS u"
)).sql()
# sqlglot.errors.OptimizeError: Column '"u"."val"' could not be resolved
```

and a reference to a column that the operator consumes (`u.a` in this query) is accepted although it no longer exists.

Expected behaviour

A column that is qualified with a pivoted source must be validated against the output columns of the operator. These are the same columns that `SELECT *` over that source already expands to:

- `UNPIVOT`: the source columns that are not listed in the `IN (...)` list, followed by the name column and the value column(s);
- `PIVOT`: the source columns that are not referenced inside the `PIVOT` clause (neither aggregated nor pivoted), followed by the generated pivot columns.

Examples (default dialect, no schema):

- `WITH cte AS (SELECT 1 AS a, 2 AS b, 3 AS c) SELECT u.val, u.name FROM cte UNPIVOT(val FOR name IN (a, b, c)) AS u` -> `WITH "cte" AS (SELECT 1 AS "a", 2 AS "b", 3 AS "c") SELECT "u"."val" AS "val", "u"."name" AS "name" FROM "cte" AS "cte" UNPIVOT("val" FOR "name" IN ("cte"."a", "cte"."b", "cte"."c")) AS "u"`
- `WITH cte AS (SELECT 1 AS a, 2 AS b, 3 AS c) SELECT u.c, u.val FROM cte UNPIVOT(val FOR name IN (a, b)) AS u` -> `WITH "cte" AS (SELECT 1 AS "a", 2 AS "b", 3 AS "c") SELECT "u"."c" AS "c", "u"."val" AS "val" FROM "cte" AS "cte" UNPIVOT("val" FOR "name" IN ("cte"."a", "cte"."b")) AS "u"`
- `WITH cte AS (SELECT 1 AS a, 2 AS b, 3 AS c) SELECT p.c, p.x FROM cte PIVOT(SUM(a) FOR b IN (2 AS x)) AS p` -> `WITH "cte" AS (SELECT 1 AS "a", 2 AS "b", 3 AS "c") SELECT "p"."c" AS "c", "p"."x" AS "x" FROM "cte" AS "cte" PIVOT(SUM("cte"."a") FOR "cte"."b" IN (2 AS "x")) AS "p"`

Columns that are not in the output set are still errors (`sqlglot.errors.OptimizeError`, unless `validate_qualify_columns=False` or partial qualification is allowed): a misspelled name such as `u.nonexistent`, and now also a consumed column such as `u.a` in `... FROM cte UNPIVOT(val FOR name IN (a, b)) AS u` or `p.a` in the `PIVOT` example.

Compatibility

- Star expansion over pivoted sources must give the same result as before, including multi-column `UNPIVOT` in BigQuery. With `dialect="bigquery"` for parsing, qualifying and generating,

  ```sql
  WITH produce AS (SELECT 'Kale' AS product, 51 AS q1, 23 AS q2, 45 AS q3, 3 AS q4) SELECT * FROM produce UNPIVOT((first_half, second_half) FOR semesters IN ((q1, q2) AS 'h1', (q3, q4) AS 'h2'))
  ```

  gives

  ```sql
  WITH `produce` AS (SELECT 'Kale' AS `product`, 51 AS `q1`, 23 AS `q2`, 45 AS `q3`, 3 AS `q4`) SELECT `produce`.`product` AS `product`, `produce`.`semesters` AS `semesters`, `produce`.`first_half` AS `first_half`, `produce`.`second_half` AS `second_half` FROM `produce` AS `produce` UNPIVOT((`first_half`, `second_half`) FOR `semesters` IN ((`produce`.`q1`, `produce`.`q2`) AS 'h1', (`produce`.`q3`, `produce`.`q4`) AS 'h2')) AS `produce`
  ```

- Qualification of pivots over physical tables, of pivots with an alias column list, and of queries without pivot operators must not change.
