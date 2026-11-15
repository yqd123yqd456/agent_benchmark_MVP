BigQuery to DuckDB: `DATE_TRUNC(date, WEEK(<weekday>))` is transpiled to SQL that DuckDB cannot run

A BigQuery query that truncates a date to a week starting on a given weekday fails once transpiled to DuckDB:

```python
import sqlglot
print(sqlglot.transpile("SELECT DATE_TRUNC(date, WEEK(MONDAY))", read="bigquery", write="duckdb")[0])
# currently: SELECT DATE_TRUNC(WEEK(MONDAY), date)
# DuckDB: Binder Error: Referenced column "MONDAY" not found in FROM clause!
```

In BigQuery, `WEEK(<weekday>)` truncates to the most recent `<weekday>` on or before the date; plain `WEEK` is the same as `WEEK(SUNDAY)`. DuckDB's `DATE_TRUNC('WEEK', d)` always returns the Monday of the week.

Expected DuckDB output for `SELECT DATE_TRUNC(date, WEEK(<weekday>))`:

- `WEEK(MONDAY)` -> `SELECT DATE_TRUNC('WEEK', date)`
- For a weekday that is `k` days after Monday (`TUESDAY` = 1 ... `SATURDAY` = 5), shift the date back by `k` days before truncating and forward again afterwards, cast to `DATE`. For `WEEK(TUESDAY)`: `SELECT CAST(DATE_TRUNC('WEEK', date + INTERVAL '-1' DAY) + INTERVAL '1' DAY AS DATE)`
- `WEEK(SUNDAY)` uses the opposite shift of one day: `SELECT CAST(DATE_TRUNC('WEEK', date + INTERVAL '1' DAY) + INTERVAL '-1' DAY AS DATE)`

Writing the parsed statement back as BigQuery keeps `WEEK(<weekday>)`, except that `WEEK(SUNDAY)` is written as `WEEK`. Other `DATE_TRUNC` units must keep their current output.
