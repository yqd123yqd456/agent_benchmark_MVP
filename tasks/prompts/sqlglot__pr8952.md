`REGEXP_REPLACE` with an omitted replacement argument crashes the generator (`KeyError: 'replacement'`)

Transpiling a `REGEXP_REPLACE` call that omits the replacement argument crashes for the BigQuery, Hive, Spark2, Spark and Databricks outputs. The two-argument form is accepted by several input dialects (e.g. Oracle, where it removes the matches), so generation should not raise an unhandled Python error.

```python
import sqlglot
sqlglot.transpile("SELECT REGEXP_REPLACE('abc', 'b')", read="oracle", write="bigquery")
# KeyError: 'replacement'
```

Expected behaviour: for those five output dialects an omitted replacement is written as an empty string, which matches Oracle's behaviour of removing the matches, e.g. Oracle `REGEXP_REPLACE('abcb', 'b')` -> `REGEXP_REPLACE('abcb', 'b', '')`. An explicitly given replacement, including an explicit `NULL`, is kept as it is.
