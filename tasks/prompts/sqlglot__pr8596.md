Teradata: window aggregates with `ORDER BY` and no frame clause silently become running totals when transpiled

```python
import sqlglot
sql = "SELECT SUM(x) OVER (PARTITION BY p ORDER BY d) FROM t"
print(sqlglot.transpile(sql, read="teradata", write="snowflake")[0])
# currently: SELECT SUM(x) OVER (PARTITION BY p ORDER BY d NULLS FIRST) FROM t
```

In Teradata, a window aggregate (`SUM`, `AVG`, `COUNT`, `MIN`, `MAX`, ...) that has `ORDER BY` but no `ROWS` clause covers the whole partition. ANSI-default engines such as Snowflake, DuckDB and Postgres use `RANGE BETWEEN UNBOUNDED PRECEDING AND CURRENT ROW` in that case, i.e. a running total. The query transpiles without error but returns different numbers.

Expected behaviour when reading Teradata:

- A window aggregate with `ORDER BY` and no frame is written for other dialects with the explicit whole-partition frame, e.g. for Snowflake: `SELECT SUM(x) OVER (PARTITION BY p ORDER BY d NULLS FIRST ROWS BETWEEN UNBOUNDED PRECEDING AND UNBOUNDED FOLLOWING) FROM t`.
- Written back as Teradata, the statement is unchanged (no frame is added). Conversely, a Teradata window aggregate that spells out `ROWS BETWEEN UNBOUNDED PRECEDING AND UNBOUNDED FOLLOWING` after an `ORDER BY` is written back to Teradata without the frame, since it is the default there.
- Nothing changes for windows without `ORDER BY`, for windows that already have another explicit frame, or for functions that are not aggregates (ranking and navigation functions such as `RANK`, `ROW_NUMBER`, `LAG`, `FIRST_VALUE`).
