Snowflake to DuckDB: `TRUNC` with a non-integer scale argument produces SQL that DuckDB rejects

In Snowflake the second argument of the numeric `TRUNC(value, scale)` function (also spelled `TRUNCATE`) does not have to be an integer; it may be a `DECIMAL`, a float, or another numeric type. DuckDB's `TRUNC` only accepts an integer scale. sqlglot currently passes the scale through unchanged, so a Snowflake query such as `SELECT TRUNC(a, b::FLOAT)` is written for DuckDB as `SELECT TRUNC(a, CAST(b AS DOUBLE))`, which fails in DuckDB.

Expected behaviour

Reading Snowflake and writing DuckDB, a scale argument whose type is known and is not an integer (a non-integer numeric literal, or an explicit cast to a non-integer type) is wrapped in a cast to `INT`. The original scale expression is kept inside the new cast, and the first argument is not touched. The output must have exactly this form:

- `SELECT TRUNC(a, b::FLOAT)` -> `SELECT TRUNC(a, CAST(CAST(b AS DOUBLE) AS INT))`
- `TRUNC(x, 2.5)` -> `TRUNC(x, CAST(2.5 AS INT))`

What must stay unchanged

- An integer literal scale gets no cast: `TRUNC(4.603, 2)` is still `TRUNC(4.603, 2)` in DuckDB, and `TRUNC(x)` stays `TRUNC(x)`.
- Snowflake to Snowflake output is the same as before for every form, including scales cast to `DECIMAL`.
