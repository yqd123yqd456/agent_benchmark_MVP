Oracle: `VARIANCE` and `VAR_SAMP` are treated as the same function although they differ for a single row

Oracle has two sample-variance aggregates. `VAR_SAMP(x)` returns NULL when the group has exactly one non-NULL value, like the sample variance of other databases. Oracle's `VARIANCE(x)` returns 0 in that case. sqlglot parses both into the same expression, so Oracle `VAR_SAMP(x)` is written back as `VARIANCE(x)` (a different result), and Oracle `VARIANCE(x)` is transpiled to the plain sample variance of other dialects.

Expected behaviour

1. Oracle to Oracle: both functions round-trip under their own name, also with `DISTINCT` and as a window function.

   - `SELECT VARIANCE(x) FROM t`, `SELECT VARIANCE(DISTINCT x) FROM t`, `SELECT VARIANCE(x) OVER (PARTITION BY y) FROM t` are unchanged.
   - `SELECT VAR_SAMP(x) FROM t` stays `SELECT VAR_SAMP(x) FROM t`.

2. Oracle `VARIANCE` to another dialect: as a plain aggregate it becomes `CASE WHEN COUNT(<arg>) = 1 THEN 0 ELSE <sample variance of the target>(<arg>) END`, where `<arg>` is the argument as written, including `DISTINCT`. The sample variance keeps the name the target dialect already uses (`VARIANCE` in DuckDB, `VAR_SAMP` in Postgres, and so on for the other dialects).

   - DuckDB: `SELECT CASE WHEN COUNT(x) = 1 THEN 0 ELSE VARIANCE(x) END FROM t`
   - Postgres: `SELECT CASE WHEN COUNT(x) = 1 THEN 0 ELSE VAR_SAMP(x) END FROM t`
   - Postgres, `SELECT VARIANCE(DISTINCT x) FROM t`: `SELECT CASE WHEN COUNT(DISTINCT x) = 1 THEN 0 ELSE VAR_SAMP(DISTINCT x) END FROM t`

   When Oracle's `VARIANCE` is used as a window function (`VARIANCE(x) OVER (...)`), this rewrite is not possible in another dialect. The generator must report it as unsupported: with `unsupported_level=ErrorLevel.RAISE`, `parse_one("SELECT VARIANCE(x) OVER (PARTITION BY y) FROM t", read="oracle").sql("postgres", unsupported_level=ErrorLevel.RAISE)` raises `sqlglot.errors.UnsupportedError`.

3. Sample variance of other dialects to Oracle: it is the NULL-returning function, so it becomes `VAR_SAMP`. `SELECT VARIANCE(x) FROM t` read as DuckDB or Postgres gives `SELECT VAR_SAMP(x) FROM t` in Oracle. Oracle's `VAR_SAMP` does not accept `DISTINCT`; generating Oracle SQL for a sample variance with `DISTINCT` (for example Postgres `SELECT VAR_SAMP(DISTINCT x) FROM t`) must be reported as unsupported (`UnsupportedError` with `unsupported_level=ErrorLevel.RAISE`).

4. Oracle `VAR_SAMP(x)` to other dialects is their plain sample variance as before (`VARIANCE(x)` in DuckDB, `VAR_SAMP(x)` in Postgres), and the output of sample variance between non-Oracle dialects must not change.
