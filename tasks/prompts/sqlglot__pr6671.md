Snowflake to DuckDB: `DATE_FROM_PARTS` with out-of-range month or day values fails in DuckDB

Snowflake's `DATE_FROM_PARTS(year, month, day)` (also spelled `DATEFROMPARTS`) accepts month and day values outside the calendar range and rolls them over: `DATE_FROM_PARTS(2026, 1, 100)` is 2026-04-10, month 14 is February of the next year, month 0 / day 0 and negative values go backwards. sqlglot transpiles the call to DuckDB's `MAKE_DATE(year, month, day)`, which raises an error for such values.

Expected behaviour

Reading Snowflake and writing DuckDB, every `DATE_FROM_PARTS(year, month, day)` call becomes date arithmetic that starts at the first of January of the year and adds the month and day offsets as intervals. The output must have exactly this form (the tests compare SQL strings):

```
CAST(MAKE_DATE(<year>, 1, 1) + INTERVAL (<month> - 1) MONTH + INTERVAL (<day> - 1) DAY AS DATE)
```

The rewrite is applied to all Snowflake calls, whatever the arguments are (in-range literals, out-of-range literals, `NULL`, columns, expressions); no attempt is made to detect in-range values. An argument that is itself a binary expression is parenthesized inside the subtraction.

- `SELECT DATE_FROM_PARTS(2026, 1, 100)` -> `SELECT CAST(MAKE_DATE(2026, 1, 1) + INTERVAL (1 - 1) MONTH + INTERVAL (100 - 1) DAY AS DATE)`
- `SELECT DATE_FROM_PARTS(2026, -14, -32)` -> `SELECT CAST(MAKE_DATE(2026, 1, 1) + INTERVAL (-14 - 1) MONTH + INTERVAL (-32 - 1) DAY AS DATE)`
- `SELECT DATE_FROM_PARTS(2026, NULL, 100)` -> `SELECT CAST(MAKE_DATE(2026, 1, 1) + INTERVAL (NULL - 1) MONTH + INTERVAL (100 - 1) DAY AS DATE)`
- `SELECT DATE_FROM_PARTS(2024 + 2, 1 + 2, 2 + 3)` -> `SELECT CAST(MAKE_DATE(2024 + 2, 1, 1) + INTERVAL ((1 + 2) - 1) MONTH + INTERVAL ((2 + 3) - 1) DAY AS DATE)`
- `SELECT DATE_FROM_PARTS(year, month, date)` -> `SELECT CAST(MAKE_DATE(year, 1, 1) + INTERVAL (month - 1) MONTH + INTERVAL (date - 1) DAY AS DATE)`

Compatibility

- Snowflake to Snowflake is unchanged: `SELECT DATE_FROM_PARTS(2026, 14, 32)` round-trips.
- Only calls that come from Snowflake get the new form. The same function read from dialects whose function does not roll over (for example `DATE(2026, 1, 15)` in BigQuery, `DATEFROMPARTS` in T-SQL, DuckDB's own `MAKE_DATE`) must still be written as `MAKE_DATE(year, month, day)` in DuckDB, and the output of other target dialects must not change.
