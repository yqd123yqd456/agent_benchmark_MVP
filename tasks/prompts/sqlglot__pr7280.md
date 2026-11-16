BigQuery: `NULLS FIRST` / `NULLS LAST` is dropped from the `ORDER BY` of window functions that support it

BigQuery does not accept `ASC NULLS LAST` or `DESC NULLS FIRST` in the `ORDER BY` of aggregate functions, so sqlglot's BigQuery generator removes such a null ordering and reports it as unsupported. It currently does the same for every window function. However, BigQuery's navigation and numbering functions do accept an explicit null ordering in their window `ORDER BY`, so for them the clause must be kept and no "unsupported" warning must be produced.

Expected behaviour (read and write dialect `bigquery`)

For these functions used with `OVER (...)`:

`FIRST_VALUE`, `LAST_VALUE`, `NTH_VALUE`, `LAG`, `LEAD`, `CUME_DIST`, `DENSE_RANK`, `NTILE`, `PERCENT_RANK`, `RANK`, `ROW_NUMBER`

an `ORDER BY ... ASC NULLS LAST` or `ORDER BY ... DESC NULLS FIRST` inside the window is generated unchanged when the window has no frame clause or has a `ROWS` frame. Both statements below must round-trip exactly, without an unsupported warning:

```sql
WITH t AS (SELECT 1 AS id, 2 AS col1) SELECT RANK() OVER (PARTITION BY id ORDER BY col1 ASC NULLS LAST) FROM t
```

```sql
WITH t AS (SELECT 1 AS id, 2 AS col1) SELECT LAST_VALUE(col1) OVER (PARTITION BY id ORDER BY col1 DESC NULLS FIRST ROWS BETWEEN UNBOUNDED PRECEDING AND UNBOUNDED FOLLOWING) FROM t
```

Everything else keeps the current behaviour: with a `RANGE` frame, and for aggregate functions used as window functions (for example `SUM(...) OVER (...)`) or as plain aggregates, the unsupported null ordering is still removed and reported.
