Databricks: timestamp precisions that Databricks rejects are emitted

The Databricks generator emits any timestamp precision it is given. Databricks only accepts a parameterless `TIMESTAMP`, or a precision from 6 to 9. A precision of 0 to 5 (or above 9) carried over from another dialect therefore produces SQL that Databricks rejects with `INVALID_TIMESTAMP_PRECISION`. The most common source is a Trino timestamp literal without a fractional part, which parses as precision 0.

```python
import sqlglot
print(sqlglot.transpile("SELECT CAST(x AS TIMESTAMP(3))", read="snowflake", write="databricks")[0])
# currently: SELECT CAST(x AS TIMESTAMP(3))
```

Expected behaviour when writing Databricks SQL: for every type that is written as a Databricks timestamp type (`TIMESTAMP`, `TIMESTAMP_NTZ`, `TIMESTAMP_LTZ`, including types of other dialects that map to them), a numeric precision outside 6 to 9 is dropped, and a precision from 6 to 9 is kept. For example

- snowflake `SELECT CAST(x AS TIMESTAMP(3))` -> `SELECT CAST(x AS TIMESTAMP)`
- trino `SELECT TIMESTAMP '2024-01-01 00:00:00'` -> `SELECT CAST('2024-01-01 00:00:00' AS TIMESTAMP)`
