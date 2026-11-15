Oracle to DuckDB: `ADD_MONTHS` does not return the last day of the month

```python
import sqlglot
sqlglot.transpile("SELECT ADD_MONTHS(DATE '2024-02-29', 1)", read="oracle", write="duckdb")[0]
# "SELECT CAST(CAST('2024-02-29' AS DATE) + INTERVAL 1 MONTH AS DATE)"
```

Oracle returns `2024-03-31`; the DuckDB output returns `2024-03-29`. Oracle's `ADD_MONTHS` returns the last day of the resulting month when the input is the last day of its month. Snowflake's `ADD_MONTHS` has the same rule and is already transpiled correctly.

Expected behaviour: Oracle's `ADD_MONTHS` is handled the same way as Snowflake's, so that for the statement above the DuckDB output is exactly what sqlglot already generates for the equivalent Snowflake input `SELECT ADD_MONTHS(CAST('2024-02-29' AS DATE), 1)`. Writing the parsed Oracle statement back gives `SELECT ADD_MONTHS(TO_DATE('2024-02-29', 'YYYY-MM-DD'), 1)` for Oracle and `SELECT ADD_MONTHS(CAST('2024-02-29' AS DATE), 1)` for Snowflake.
