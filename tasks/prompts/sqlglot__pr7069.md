Snowflake to DuckDB: `ARRAY_DISTINCT` is not transpiled, and NULL elements must be preserved

Snowflake's `ARRAY_DISTINCT(array)` removes duplicate elements and keeps one `NULL` if the array contains NULLs. sqlglot writes the call unchanged to DuckDB, where no function of that name exists. DuckDB's equivalent is `LIST_DISTINCT(list)`, but it drops NULL elements, so a plain rename would change the result for arrays that contain NULL.

Expected behaviour

Reading Snowflake and writing DuckDB, `ARRAY_DISTINCT(<arr>)` must become an expression that returns the distinct non-NULL elements plus one `NULL` when the array contains at least one NULL, and the plain `LIST_DISTINCT` otherwise. The presence of NULLs is detected by comparing the array length with the count of non-NULL elements. The output must have exactly this form for every argument, whether or not it contains a literal NULL (the tests compare SQL strings):

```
CASE WHEN ARRAY_LENGTH(<arr>) <> LIST_COUNT(<arr>) THEN LIST_APPEND(LIST_DISTINCT(LIST_FILTER(<arr>, _u -> NOT _u IS NULL)), NULL) ELSE LIST_DISTINCT(<arr>) END
```

- `SELECT ARRAY_DISTINCT(['A', NULL, 'B', NULL])` -> `SELECT CASE WHEN ARRAY_LENGTH(['A', NULL, 'B', NULL]) <> LIST_COUNT(['A', NULL, 'B', NULL]) THEN LIST_APPEND(LIST_DISTINCT(LIST_FILTER(['A', NULL, 'B', NULL], _u -> NOT _u IS NULL)), NULL) ELSE LIST_DISTINCT(['A', NULL, 'B', NULL]) END`
- `SELECT ARRAY_DISTINCT([1, 2, 2, 3, 1])` -> `SELECT CASE WHEN ARRAY_LENGTH([1, 2, 2, 3, 1]) <> LIST_COUNT([1, 2, 2, 3, 1]) THEN LIST_APPEND(LIST_DISTINCT(LIST_FILTER([1, 2, 2, 3, 1], _u -> NOT _u IS NULL)), NULL) ELSE LIST_DISTINCT([1, 2, 2, 3, 1]) END`

Compatibility

- Snowflake to Snowflake is unchanged: `SELECT ARRAY_DISTINCT(['A', 'B', 'A'])` and `SELECT ARRAY_DISTINCT(['A', NULL, 'B', NULL])` round-trip.
- The existing test suite of the other dialects must keep passing.
