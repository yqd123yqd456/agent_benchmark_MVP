DuckDB `ARRAY_SLICE(arr, begin, end)` is transpiled to `SLICE(arr, begin, end)`, but the third argument of `SLICE` is a length

DuckDB's `ARRAY_SLICE(arr, begin, end)` takes two 1-based, inclusive positions. `SLICE(arr, start, length)` in Spark (`spark2`, `spark`, `databricks`) and in Presto/Trino takes a start position and a length. The DuckDB call is currently copied argument by argument, so `ARRAY_SLICE([1, 2, 3, 4], 2, 3)` (elements 2 to 3, i.e. `[2, 3]`) becomes `SLICE(ARRAY(1, 2, 3, 4), 2, 3)`, which returns three elements.

Expected behaviour (read `duckdb`; write `spark2`, `spark`, `databricks`, `presto`, `trino`)

When `begin` and `end` are both non-negative integer literals (and no step argument is given), the end position is converted to a length at transpile time:

- `start = max(begin, 1)` (DuckDB treats position 0 like position 1; `SLICE` does not accept 0);
- `length = max(end - start + 1, 0)` (an end before the start gives an empty slice, never a negative length).

| DuckDB | Spark | Presto |
|---|---|---|
| `SELECT ARRAY_SLICE([1, 2, 3, 4], 2, 3)` | `SELECT SLICE(ARRAY(1, 2, 3, 4), 2, 2)` | `SELECT SLICE(ARRAY[1, 2, 3, 4], 2, 2)` |
| `ARRAY_SLICE(x, 0, 2)` | `SLICE(x, 1, 2)` | `SLICE(x, 1, 2)` |
| `ARRAY_SLICE(x, 3, 2)` | `SLICE(x, 3, 0)` | `SLICE(x, 3, 0)` |

In every other case (a negative bound, which counts from the end of the array, or a bound that is not an integer literal) the arguments are passed through unchanged, as today: `ARRAY_SLICE(CASE WHEN RANDOM() < 0.5 THEN [1] ELSE [1, 2] END, -1, 2)` -> Spark `SLICE(CASE WHEN RAND() < 0.5 THEN ARRAY(1) ELSE ARRAY(1, 2) END, -1, 2)`.

Compatibility

- DuckDB to DuckDB is unchanged: `SELECT ARRAY_SLICE([1, 2, 3, 4], 2, 3)` round-trips.
- The conversion applies only to slices read from DuckDB. Slices read from dialects whose third argument already is a length are generated unchanged: ClickHouse `arraySlice(x, 2, 3)`, Presto `SLICE(x, 2, 3)` and Spark `SLICE(x, 2, 3)` all give Spark `SLICE(x, 2, 3)`.
