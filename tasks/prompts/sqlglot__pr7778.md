Presto/Trino `FROM_ISO8601_DATE` is passed through verbatim to dialects that do not have it

`FROM_ISO8601_DATE(string)` is a Presto/Trino function that parses an ISO 8601 date string into a date. sqlglot does not recognise it, so when a Presto or Trino query is transpiled, the call is copied unchanged into every target dialect, where the function does not exist:

```python
import sqlglot
sqlglot.transpile("SELECT FROM_ISO8601_DATE(col) FROM t", read="trino", write="snowflake")[0]
# actual:   SELECT FROM_ISO8601_DATE(col) FROM t
# expected: SELECT CAST(col AS DATE) FROM t
```

Expected behaviour

When `FROM_ISO8601_DATE(<arg>)` is read from Presto or Trino:

- For target dialects other than the Presto family, it is written as a cast of its argument to a date, with exactly the text `CAST(<arg> AS DATE)`. This is the default for all dialects, not a list of selected ones; it must hold at least for DuckDB, Snowflake, Spark, Databricks and BigQuery.
- For Presto and Trino (and dialects derived from them, such as Athena), the native function is kept: `FROM_ISO8601_DATE(<arg>)` round-trips unchanged.

The argument itself is rendered as usual for the target dialect.
