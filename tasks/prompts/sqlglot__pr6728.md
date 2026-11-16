DuckDB: transpile Snowflake's `NEXT_DAY` and `PREVIOUS_DAY`

Snowflake's `NEXT_DAY(date_or_timestamp, day_name)` returns the date of the first occurrence of the given weekday strictly after the input date; `PREVIOUS_DAY(date_or_timestamp, day_name)` returns the date of the last occurrence strictly before it. The day name is matched case-insensitively by its first letters (`'Monday'`, `'MO'`, `'Fr'`, ...). Both return a `DATE`, also for a timestamp input. DuckDB has no such functions; today SQLGlot emits `NEXT_DAY(...)` / `PREVIOUS_DAY(...)` unchanged for DuckDB.

Both functions must be generated for DuckDB as date arithmetic. The exact text is checked, so use exactly this shape (weekday numbers are ISO: Monday = 1 ... Sunday = 7; `<date>` is the first argument as generated for DuckDB, `<target>` is described below):

- `NEXT_DAY(<date>, <day>)` -> `CAST(<date> + INTERVAL ((((<target> - ISODOW(<date>)) + 6) % 7) + 1) DAY AS DATE)`
- `PREVIOUS_DAY(<date>, <day>)` -> `CAST(<date> - INTERVAL ((((ISODOW(<date>) - <target>) + 6) % 7) + 1) DAY AS DATE)`

`<target>`:

- If the day name is a string literal, it is the ISO weekday number of the weekday whose English name starts with the literal, compared case-insensitively (`'Monday'` -> `1`, `'WE'` -> `3`, `'Fr'` / `'Friday'` -> `5`).
- If the day name is any other expression (for example a column), it is this `CASE` expression, with `<day>` being the expression:

  `CASE WHEN STARTS_WITH(UPPER(<day>), 'MO') THEN 1 WHEN STARTS_WITH(UPPER(<day>), 'TU') THEN 2 WHEN STARTS_WITH(UPPER(<day>), 'WE') THEN 3 WHEN STARTS_WITH(UPPER(<day>), 'TH') THEN 4 WHEN STARTS_WITH(UPPER(<day>), 'FR') THEN 5 WHEN STARTS_WITH(UPPER(<day>), 'SA') THEN 6 WHEN STARTS_WITH(UPPER(<day>), 'SU') THEN 7 END`

Examples (read `snowflake`, write `duckdb`):

- `SELECT NEXT_DAY(CAST('2024-01-05' AS DATE), 'WE')` -> `SELECT CAST(CAST('2024-01-05' AS DATE) + INTERVAL ((((3 - ISODOW(CAST('2024-01-05' AS DATE))) + 6) % 7) + 1) DAY AS DATE)`
- `SELECT NEXT_DAY(CAST('2024-01-01 10:30:45' AS TIMESTAMP), 'Friday')` -> `SELECT CAST(CAST('2024-01-01 10:30:45' AS TIMESTAMP) + INTERVAL ((((5 - ISODOW(CAST('2024-01-01 10:30:45' AS TIMESTAMP))) + 6) % 7) + 1) DAY AS DATE)`
- `SELECT PREVIOUS_DAY(DATE '2024-01-15', 'Fr')` -> `SELECT CAST(CAST('2024-01-15' AS DATE) - INTERVAL ((((ISODOW(CAST('2024-01-15' AS DATE)) - 5) + 6) % 7) + 1) DAY AS DATE)`
- `SELECT PREVIOUS_DAY(DATE '2024-01-15', day_column)` -> `SELECT CAST(CAST('2024-01-15' AS DATE) - INTERVAL ((((ISODOW(CAST('2024-01-15' AS DATE)) - CASE WHEN STARTS_WITH(UPPER(day_column), 'MO') THEN 1 WHEN STARTS_WITH(UPPER(day_column), 'TU') THEN 2 WHEN STARTS_WITH(UPPER(day_column), 'WE') THEN 3 WHEN STARTS_WITH(UPPER(day_column), 'TH') THEN 4 WHEN STARTS_WITH(UPPER(day_column), 'FR') THEN 5 WHEN STARTS_WITH(UPPER(day_column), 'SA') THEN 6 WHEN STARTS_WITH(UPPER(day_column), 'SU') THEN 7 END) + 6) % 7) + 1) DAY AS DATE)`

Snowflake output is unchanged: both functions round-trip in Snowflake (`DATE '2024-01-15'` is written `CAST('2024-01-15' AS DATE)` as before), e.g. `SELECT PREVIOUS_DAY(DATE '2024-01-15', 'Monday')` -> `SELECT PREVIOUS_DAY(CAST('2024-01-15' AS DATE), 'Monday')`.
