BigQuery: support the `AI.FORECAST` table function

BigQuery has two forecast table functions. `ML.FORECAST(MODEL <model>, ...)` is already supported. `AI.FORECAST` has a different signature and currently raises a `ParseError`:

```sql
SELECT * FROM AI.FORECAST(TABLE citibike_trips, data_col => 'num_trips', timestamp_col => 'date', horizon => 30)
```

Expected behaviour (read and write dialect `bigquery`)

`AI.FORECAST(<input>, <name> => <value>, ...)` can be used as a table source in `FROM`.

- `<input>` is either `TABLE <table name>` or a parenthesized query `(SELECT ...)`. On output the keyword `TABLE` is written in front of a table name and not in front of a query.
- The remaining arguments are named arguments (`name => value`). BigQuery defines `data_col`, `timestamp_col`, `model`, `id_cols`, `horizon`, `forecast_end_timestamp`, `confidence_level`, `output_historical_time_series` and `context_window`; all are optional for the parser and are written back as `name => value`.
- The `AI.` prefix is preserved.

These statements must round-trip unchanged:

- `SELECT * FROM AI.FORECAST(TABLE citibike_trips, data_col => 'num_trips', timestamp_col => 'date', horizon => 30)`
- `SELECT * FROM AI.FORECAST((SELECT * FROM citibike_trips), data_col => 'num_trips', timestamp_col => 'date', horizon => 30)`

Must be kept

`ML.FORECAST` keeps its current behaviour, for example `SELECT * FROM ML.FORECAST(MODEL mydataset.mymodel, STRUCT(30 AS horizon, 0.8 AS confidence_level))` and `SELECT * FROM ML.FORECAST(MODEL `mydataset.mymodel`, TABLE t, STRUCT(2 AS horizon))` round-trip unchanged.

Interface contract

The tests check only the generated SQL. No expression class or argument name is asserted.
