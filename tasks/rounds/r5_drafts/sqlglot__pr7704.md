DuckDB: BigQuery `PARSE_DATETIME` is emitted unchanged, which DuckDB rejects

BigQuery's `PARSE_DATETIME(format, value)` parses a string into a `DATETIME`. When transpiling from BigQuery to DuckDB the call is currently written as `PARSE_DATETIME(...)`, a function DuckDB does not have.

Expected behaviour (read `bigquery`, write `duckdb`)

- The call is generated with DuckDB's `STRPTIME(value, format)`, which already returns a timestamp, so no cast is added. The format string is converted to DuckDB's format elements in the same way as for the other BigQuery parse/format functions (`%F` -> `%Y-%m-%d`, `%T` -> `%H:%M:%S`, `%e` -> `%-d`, `%E6S` -> `%S.%f`, ...).
- When the input has no year, BigQuery uses 1970 while DuckDB uses 1900. To keep BigQuery's result, a year is prepended to both arguments: the value becomes `'1970 ' || <value>` and the format becomes `'%Y ' || <format>`. This is done for every `PARSE_DATETIME` call read from BigQuery, also when the format already contains a year (DuckDB then uses the last `%Y` match, so the real year wins).

The exact output is:

- `SELECT PARSE_DATETIME('%Y-%m-%d %H:%M:%S', '2023-01-15 14:30:00')` -> `SELECT STRPTIME('1970 ' || '2023-01-15 14:30:00', '%Y ' || '%Y-%m-%d %H:%M:%S')`
- `SELECT PARSE_DATETIME('%H:%M:%E6S', '15:30:00.123456')` -> `SELECT STRPTIME('1970 ' || '15:30:00.123456', '%Y ' || '%H:%M:%S.%f')`
- `SELECT PARSE_DATETIME('%a %b %e %I:%M:%S %Y', 'Thu Dec 25 07:30:00 2008')` -> `SELECT STRPTIME('1970 ' || 'Thu Dec 25 07:30:00 2008', '%Y ' || '%a %b %-d %I:%M:%S %Y')`

Compatibility

The output for dialects without special handling of this function must not change. In particular, whatever is used to remember that the BigQuery default year applies must not show up as an additional function argument:

- BigQuery `SELECT PARSE_DATETIME('%F %T', '2023-01-15 14:30:00')` -> Snowflake `SELECT PARSE_DATETIME('2023-01-15 14:30:00', '%Y-%m-%d %H:%M:%S')` (as today)
- BigQuery to BigQuery output of `PARSE_DATETIME` is unchanged (e.g. `SELECT PARSE_DATETIME('%Y-%m-%d', x)` -> `SELECT PARSE_DATETIME('%F', x)`, as today).
