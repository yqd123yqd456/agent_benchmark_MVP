Lineage: multi-column `UNPIVOT` and `PIVOT`/`UNPIVOT` with an alias column list are traced incorrectly

`sqlglot.lineage.lineage` already traces the columns of a simple `UNPIVOT (value FOR name IN (a, b))`: the value column and the name column have one downstream node per column of the `IN (...)` list, and other columns pass through to the source. Two forms are not handled correctly yet. Below, `node = lineage(column, sql, schema=schema, dialect=...)` and "downstream names" means `[d.name for d in node.downstream]`.

1. `UNPIVOT` with several value columns

```sql
SELECT product, semesters, first_half_sales, second_half_sales
FROM produce
UNPIVOT((first_half_sales, second_half_sales) FOR semesters IN ((q1, q2) AS 'semester_1', (q3, q4) AS 'semester_2'))
```

with `dialect="bigquery"` and `schema = {"produce": {"product": "string", "q1": "int64", "q2": "int64", "q3": "int64", "q4": "int64"}}`.

Each entry of the `IN` list is a tuple with one source column per value column. The i-th value column is derived only from the i-th column of every entry; the name column is derived from all columns of all entries. Order is the order of the `IN` list. Expected downstream names:

- `first_half_sales`: `["produce.q1", "produce.q3"]`
- `second_half_sales`: `["produce.q2", "produce.q4"]`
- `semesters`: `["produce.q1", "produce.q2", "produce.q3", "produce.q4"]`
- `product`: `["produce.product"]`

The downstream nodes must be attributed to the unpivoted source (`produce.q1`), also in dialects where the columns of the `IN` list are not qualified with a table name.

2. Alias column list on the pivot operator

`... UNPIVOT(...) AS t(c1, c2, ...)` and `... PIVOT(...) AS p(c1, c2, ...)` rename the output columns of the operator by position. The output columns of an `UNPIVOT` are the columns of the source that are not unpivoted, in source order, followed by the name column and the value column(s); the output columns of a `PIVOT` are the source columns that are neither aggregated nor pivoted, followed by the generated pivot columns. Lineage of a renamed column must be the lineage of the output column at the same position.

With `dialect="snowflake"` and `schema = {"monthly_sales": {"empid": "int", "dept": "text", "jan": "int", "feb": "int"}}`:

```sql
WITH src AS (SELECT empid, dept, jan, feb FROM monthly_sales)
SELECT m, s, e FROM src UNPIVOT(sales FOR month IN (jan, feb)) AS t(e, d, m, s)
```

Here the outputs `empid, dept, month, sales` are renamed to `e, d, m, s`.

- `s` and `m`: downstream names `["SRC.JAN", "SRC.FEB"]`; `node.downstream[0].downstream[0].name` is `"MONTHLY_SALES.JAN"` and `node.downstream[1].downstream[0].name` is `"MONTHLY_SALES.FEB"`.
- `e`: `node.downstream[0].name` is `"SRC.EMPID"`, and its first downstream node is `"MONTHLY_SALES.EMPID"`.

The positions can only be determined when the columns of the source are known:

- For a CTE or subquery they are its projections.
- For a physical table they come from the `schema` passed to `lineage`. For `SELECT m, s, e FROM monthly_sales UNPIVOT(sales FOR month IN (jan, feb)) AS t(e, d, m, s)` with the schema above, `s` and `m` give `["MONTHLY_SALES.JAN", "MONTHLY_SALES.FEB"]` and `e` gives `["MONTHLY_SALES.EMPID"]`.
- If the source columns are not known (no schema for a table, or the source selects `*` that cannot be expanded), the renames must not be applied at all, because they would be aligned with the wrong columns. Without a schema,

  ```sql
  WITH src AS (SELECT * FROM monthly_sales)
  SELECT d FROM src UNPIVOT(sales FOR month IN (jan, feb)) AS t(e, d, m, s)
  ```

  with `dialect="snowflake"` gives the downstream names `["SRC.D"]` for `d`.

The same applies to `PIVOT`. Without schema and dialect,

```sql
SELECT x FROM (SELECT value, category FROM sample_data) AS sd
PIVOT (SUM(value) FOR category IN ('a', 'b')) AS p(x, y)
```

`lineage("x", sql)` has `node.downstream[0].name == "sd.value"` and `node.downstream[0].downstream[0].name == "sample_data.value"`.

Compatibility

Lineage of single-value `UNPIVOT`, of `PIVOT` without an alias column list and of queries without pivot operators must not change. The public signature of `lineage` stays as it is.
