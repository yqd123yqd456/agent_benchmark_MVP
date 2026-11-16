BigQuery: wrong results when transpiling Trino `APPROX_PERCENTILE` and DuckDB `LIST_DISTINCT(LIST(x))`

Three transpilation paths into BigQuery produce SQL that is wrong or invalid.

1. Trino `APPROX_PERCENTILE` with three arguments

In Trino the three-argument form is `APPROX_PERCENTILE(x, weight, percentage)`. sqlglot parses it like Presto's `APPROX_PERCENTILE(x, percentage, accuracy)`, so the weight is taken for the percentage: `APPROX_PERCENTILE(col, 1, 0.5)` becomes `APPROX_QUANTILES(col, 1)[1]` in BigQuery.

Expected, for `read="trino"`:

- The three-argument form is parsed with the second argument as the weight and the third as the quantile (a scalar or an array, any expression as weight). It round-trips unchanged in Trino, e.g. `APPROX_PERCENTILE(x, w + 1, ARRAY[0.25, 0.5])`.
- The two- and four-argument forms are parsed as before.
- To BigQuery, a weight is only acceptable if it is the numeric literal `1`: `APPROX_PERCENTILE(col, 1, 0.5)` -> `APPROX_QUANTILES(col, 2)[1]`. Any other weight — another number (`2`), a column (`w`), or a quoted identifier that merely is named `"1"` — is unsupported: the existing message `APPROX_QUANTILE needs a literal quantile and no weight` is reported (a warning by default, `UnsupportedError` with `unsupported_level=ErrorLevel.RAISE`) and the fallback text is the generic function rendering with the arguments in the order value, quantile, weight:
  - `APPROX_PERCENTILE(col, 2, 0.5)` -> `APPROX_QUANTILE(col, 0.5, 2)`
  - `APPROX_PERCENTILE(col, "1", 0.5)` -> ``APPROX_QUANTILE(col, 0.5, `1`)``

For `read="presto"` nothing changes: `APPROX_PERCENTILE(x, 0.5, 0.01)` is quantile `0.5` with accuracy `0.01`, has no weight, round-trips, and gives `APPROX_QUANTILES(x, 2)[1]` in BigQuery.

2. `APPROX_PERCENTILE` used as a window function

BigQuery's `APPROX_QUANTILES` cannot be used with `OVER`. When the percentile call itself is the windowed function (also with a `FILTER` clause between it and `OVER`), e.g. Trino `APPROX_PERCENTILE(x, 0.5) OVER (PARTITION BY y)` or `APPROX_PERCENTILE(x, 0.5) FILTER(WHERE x > 0) OVER ()`, the BigQuery generator must report unsupported with the message `APPROX_QUANTILES does not support window functions` (raising `UnsupportedError` under `ErrorLevel.RAISE`) instead of silently emitting `APPROX_QUANTILES(x, 2)[1] OVER (...)`.

Percentiles that are not themselves windowed keep being converted, exactly as today:

- inside the window specification: `SELECT ROW_NUMBER() OVER (ORDER BY APPROX_PERCENTILE(x, 0.5) FILTER(WHERE x > 0)) FROM t GROUP BY y` -> `SELECT ROW_NUMBER() OVER (ORDER BY APPROX_QUANTILES(IF(x > 0, x, NULL), 2)[1] NULLS LAST) FROM t GROUP BY y` (same for `PARTITION BY`);
- as the argument of another aggregate that is windowed: `SELECT SUM(APPROX_PERCENTILE(x, 0.5)) OVER () FROM t` -> `SELECT SUM(APPROX_QUANTILES(x, 2)[1]) OVER () FROM t`;
- in a subquery inside a windowed function: `SELECT SUM((SELECT APPROX_PERCENTILE(x, 0.5) FROM t)) OVER () FROM u` -> `SELECT SUM((SELECT APPROX_QUANTILES(x, 2)[1] FROM t)) OVER () FROM u`.

3. DuckDB `LIST_DISTINCT` / `ARRAY_DISTINCT` over an aggregated list

DuckDB's `LIST_DISTINCT` (alias `ARRAY_DISTINCT`) removes NULLs from the list. So `LIST_DISTINCT(LIST(x))` yields the distinct non-NULL values, an empty list if all inputs are NULL, and NULL if there are no input rows. The current BigQuery output `ARRAY_AGG(DISTINCT x)` keeps a NULL element (which BigQuery then rejects) and returns NULL instead of `[]` for all-NULL input.

Expected BigQuery output, for `read="duckdb"` (exact text):

- `LIST_DISTINCT(LIST(x))` and `ARRAY_DISTINCT(ARRAY_AGG(x))` -> `IF(COUNT(*) = 0, NULL, COALESCE(ARRAY_AGG(DISTINCT x IGNORE NULLS), []))`
- combined with a sort in either nesting order, the sort becomes the aggregate's `ORDER BY`; because NULLs are dropped, the requested NULL placement is irrelevant and is not emitted:
  - `LIST_SORT(LIST_DISTINCT(LIST(x)))` -> `IF(COUNT(*) = 0, NULL, COALESCE(ARRAY_AGG(DISTINCT x IGNORE NULLS ORDER BY x), []))`
  - `LIST_DISTINCT(LIST_SORT(LIST(x), 'DESC', 'NULLS FIRST'))` -> `IF(COUNT(*) = 0, NULL, COALESCE(ARRAY_AGG(DISTINCT x IGNORE NULLS ORDER BY x DESC), []))`

The same text is produced inside larger queries, e.g. `SELECT ARRAY_LENGTH(LIST_DISTINCT(LIST(x))) FROM UNNEST([1, NULL, 2, 1]) AS t(x) WHERE FALSE` -> `SELECT ARRAY_LENGTH(IF(COUNT(*) = 0, NULL, COALESCE(ARRAY_AGG(DISTINCT x IGNORE NULLS), []))) FROM UNNEST([1, NULL, 2, 1]) AS x WHERE FALSE`.

Unchanged: DuckDB round trip (`LIST_DISTINCT(ARRAY_AGG(x))`), DuckDB to other dialects, the distinct-array output for other source dialects (e.g. Snowflake `ARRAY_DISTINCT(ARRAY_AGG(x))` -> `ARRAY_AGG(DISTINCT x) FILTER(WHERE x IS NOT NULL)`), and a sort without distinct.

Interface contract (checked by the tests)

- Percentile calls are `exp.ApproxQuantile` nodes with the arguments `this`, `quantile`, `accuracy`, `weight` (all existing). Trino `APPROX_PERCENTILE(x, <w>, <q>)`: `args["weight"]` equals the parsed `<w>`, `args["quantile"]` equals the parsed `<q>`, `args.get("accuracy")` is `None`. Presto `APPROX_PERCENTILE(x, 0.5, 0.01)`: `args["quantile"] == exp.Literal.number("0.5")`, `args["accuracy"] == exp.Literal.number("0.01")`, `args.get("weight")` is `None`.
- Unsupported messages (matched literally): `APPROX_QUANTILES does not support window functions` and `APPROX_QUANTILE needs a literal quantile and no weight`.
