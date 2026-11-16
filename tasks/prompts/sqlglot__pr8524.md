DuckDB: Spark's `SLICE(array, start, length)` is transpiled as if the third argument were an end index

In Spark, Spark 2 and Databricks the third argument of `SLICE(array, start, length)` is the number of elements to return. DuckDB's `ARRAY_SLICE(array, begin, end)` takes an inclusive end index. sqlglot currently copies the arguments unchanged, so `SELECT SLICE(SPLIT('abcdef', ''), 2, 4)` (4 elements starting at position 2) becomes `ARRAY_SLICE(STR_SPLIT_REGEX('abcdef', ''), 2, 4)` in DuckDB, which returns 3 elements.

Expected behaviour

Reading with `spark2`, `spark` or `databricks` and writing `duckdb`, `SLICE(arr, start, length)` must become `ARRAY_SLICE(arr, <begin>, <end>)` where the end index is `begin + length - 1`. A negative Spark start counts from the end of the array, and a start that lies before the beginning of the array must give an empty result. The generated SQL must have exactly the following forms (the tests compare SQL strings).

1. `start` is a non-negative integer literal and `length` is an integer literal: the end index is folded into one literal.

   - `SLICE(ARRAY(1, 2, 3), 2, 4)` -> `ARRAY_SLICE([1, 2, 3], 2, 5)`
   - `SLICE(ARRAY(1, 2, 3), 3, 0)` -> `ARRAY_SLICE([1, 2, 3], 3, 2)`
   - `SLICE(NULL, 2, 1)` -> `ARRAY_SLICE(NULL, 2, 2)`

   Large values are not clamped: start 2, length 2147483647 gives the end 2147483648.

2. `start` is a non-negative integer literal and `length` is not an integer literal: the start is kept and the end is `(<start> + CAST(<length> AS BIGINT)) - 1`.

   - `SLICE(a, 2, n)` -> `ARRAY_SLICE(a, 2, (2 + CAST(n AS BIGINT)) - 1)`

3. `start` is a negative integer literal or not an integer literal (a column, an expression): the start is replaced by this `CASE` expression, with `<arr>` and `<start>` substituted,

   ```
   CASE WHEN <start> < -ARRAY_LENGTH(<arr>) THEN ARRAY_LENGTH(<arr>) + 1 WHEN <start> < 0 THEN ARRAY_LENGTH(<arr>) + <start> + 1 ELSE <start> END
   ```

   and the end is `(<that CASE expression> + CAST(<length> AS BIGINT)) - 1`. In this case the length is always wrapped in `CAST(... AS BIGINT)`, also when it is an integer literal.

   - `SLICE(a, s, n)` -> `ARRAY_SLICE(a, CASE WHEN s < -ARRAY_LENGTH(a) THEN ARRAY_LENGTH(a) + 1 WHEN s < 0 THEN ARRAY_LENGTH(a) + s + 1 ELSE s END, (CASE WHEN s < -ARRAY_LENGTH(a) THEN ARRAY_LENGTH(a) + 1 WHEN s < 0 THEN ARRAY_LENGTH(a) + s + 1 ELSE s END + CAST(n AS BIGINT)) - 1)`
   - `SLICE(ARRAY(1, 2, 3), -2, 2)` -> `ARRAY_SLICE([1, 2, 3], CASE WHEN -2 < -ARRAY_LENGTH([1, 2, 3]) THEN ARRAY_LENGTH([1, 2, 3]) + 1 WHEN -2 < 0 THEN ARRAY_LENGTH([1, 2, 3]) + -2 + 1 ELSE -2 END, (CASE WHEN -2 < -ARRAY_LENGTH([1, 2, 3]) THEN ARRAY_LENGTH([1, 2, 3]) + 1 WHEN -2 < 0 THEN ARRAY_LENGTH([1, 2, 3]) + -2 + 1 ELSE -2 END + CAST(2 AS BIGINT)) - 1)`

Compatibility

- Writing back to the dialect it was read from, the Spark call is unchanged: `SELECT SLICE(SPLIT('abcdef', ''), 2, 4) AS chars` round-trips in `spark2`, `spark` and `databricks`, and becomes `SELECT ARRAY_SLICE(STR_SPLIT_REGEX('abcdef', ''), 2, 5) AS chars` in DuckDB.
- The existing DuckDB output for array slices that come from other dialects (for example Snowflake's `ARRAY_SLICE`, which has an end index) must not change.
