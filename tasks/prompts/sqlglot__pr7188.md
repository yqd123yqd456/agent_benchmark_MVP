Snowflake to DuckDB: `ARRAY_SLICE` is transpiled without adjusting the indexes

Snowflake's `ARRAY_SLICE(array, from, to)` uses 0-based positions with an exclusive end. DuckDB's `ARRAY_SLICE(list, begin, end)` uses 1-based positions with an inclusive end. Negative positions count from the end of the array in both systems, but because of the exclusive/inclusive difference a negative end must be moved by one. Today SQLGlot copies the arguments unchanged, so `ARRAY_SLICE(arr, 0, 2)` returns different elements in DuckDB than in Snowflake.

Expected behaviour

When a Snowflake `ARRAY_SLICE` call is generated for DuckDB, both index arguments are adjusted at query time (they can be arbitrary expressions, so the sign is not known at transpile time). The same form is used for literals and non-literals:

- start `s` becomes `CASE WHEN s >= 0 THEN s + 1 ELSE s END`
- end `e` becomes `CASE WHEN e < 0 THEN e - 1 ELSE e END`

Examples (read `snowflake`, write `duckdb`):

- `ARRAY_SLICE(arr, s, e)` -> `ARRAY_SLICE(arr, CASE WHEN s >= 0 THEN s + 1 ELSE s END, CASE WHEN e < 0 THEN e - 1 ELSE e END)`
- `SELECT ARRAY_SLICE(arr, 1, 3)` -> `SELECT ARRAY_SLICE(arr, CASE WHEN 1 >= 0 THEN 1 + 1 ELSE 1 END, CASE WHEN 3 < 0 THEN 3 - 1 ELSE 3 END)`

Must be kept

- Snowflake to Snowflake is unchanged: `ARRAY_SLICE(arr, s, e)` round-trips.
- A slice that was read from a dialect whose `ARRAY_SLICE` is already 1-based and inclusive is not adjusted: DuckDB `SELECT ARRAY_SLICE(arr, 1, 3)` and `SELECT ARRAY_SLICE(arr, 1, 3, 2)` (with step) still round-trip in DuckDB unchanged.
- Other targets are not changed by this task (Snowflake to Spark still gives `SLICE(arr, 1, 3)`).

Interface contract

- The Snowflake call keeps being parsed into `exp.ArraySlice` (`this`, `start`, `end`). The information that the positions are 0-based with an exclusive end must be carried on that node, so that only slices of Snowflake origin are adjusted. The reference solution marks the node with an optional boolean argument `zero_based` (set to `True` by the Snowflake parser); the tests do not inspect this argument, only the generated SQL.
