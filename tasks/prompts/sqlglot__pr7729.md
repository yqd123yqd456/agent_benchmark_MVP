Lineage: columns produced by `UNPIVOT` have no lineage

`sqlglot.lineage.lineage` cannot trace the columns of a query whose source is unpivoted. In

```sql
SELECT id, metric_name, score
FROM sales UNPIVOT (score FOR metric_name IN (jan, feb))
```

the value column `score` and the name column `metric_name` are both derived from the unpivoted columns `jan` and `feb`, and `id` passes through unchanged.

Expected behaviour (examples use `dialect="snowflake"` and `schema = {"sales": {"id": "int", "jan": "int", "feb": "int"}}`; `node = lineage(column, sql, schema=schema, dialect="snowflake")`)

- For the value column and for the name column of an `UNPIVOT`, the lineage node's `downstream` list has one node per column listed in the `IN (...)` clause, in the order in which they are listed. For the query above, `[d.name for d in node.downstream]` is `["SALES.JAN", "SALES.FEB"]` both for `score` and for `metric_name`.
- A column that is not part of the `UNPIVOT` clause is traced to the source column as usual: `id` gives `["SALES.ID"]`.
- When the unpivoted source is a CTE or subquery, the downstream nodes refer to that source and continue into it:

  ```sql
  WITH src AS (SELECT id, jan, feb FROM sales)
  SELECT id, metric_name, score
  FROM src UNPIVOT (score FOR metric_name IN (jan, feb))
  ```

  For `score`, `[d.name for d in node.downstream]` is `["SRC.JAN", "SRC.FEB"]`, and each of these nodes has the corresponding table column as its own first downstream node (`node.downstream[0].downstream[0].name` is `"SALES.JAN"`, `node.downstream[1].downstream[0].name` is `"SALES.FEB"`). For `id`, the chain is `SRC.ID` and then `SALES.ID`.

Lineage for queries without `UNPIVOT`, including `PIVOT`, must not change.
