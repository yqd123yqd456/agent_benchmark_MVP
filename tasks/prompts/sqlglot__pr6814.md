StarRocks: support the `ROLLUP` index property of `CREATE TABLE`

StarRocks tables can declare rollup indexes after the column definitions (https://docs.starrocks.io/docs/sql-reference/sql-statements/table_bucket_part_index/CREATE_TABLE/#rollup-index):

```
ROLLUP (rollup_name (column_name1, column_name2, ...) [FROM from_index_name] [PROPERTIES ("key" = "value", ...)], ...)
```

The `starrocks` dialect does not understand this clause today: a `CREATE TABLE` statement that contains it falls back to an opaque `exp.Command` (with an "unsupported syntax" warning), which is passed through verbatim, so the clause is neither normalized nor handled when writing other dialects. Read and write dialect is `starrocks` unless stated otherwise.

Expected behaviour

1. The clause is accepted among the table properties that follow the column list of `CREATE TABLE` (in any position where e.g. `DISTRIBUTED BY ...` is accepted, also after it) and is generated back as

   `ROLLUP (name(col, col, ...)[ FROM base][ PROPERTIES ('k'='v', ...)], ...)`

   that is: one space after `ROLLUP`, no space between the rollup name and its column list, entries separated by `, `, and the optional parts in the order `FROM`, `PROPERTIES`. The inner `PROPERTIES` list is written like StarRocks' table-level `PROPERTIES` clause (`'k1'='v1', 'k2'='v2'`). Quoting of identifiers is preserved.

   These statements must round-trip unchanged:

   - `CREATE TABLE foo (col1 BIGINT, col2 BIGINT) ROLLUP (r1(col1, col2), r2(col1))`
   - `CREATE TABLE foo (col1 BIGINT, col2 BIGINT) DISTRIBUTED BY HASH (col1) ROLLUP (r1(event_day, siteid), r2(event_day, citycode), r3(event_day))`
   - `CREATE TABLE foo (col1 BIGINT, col2 BIGINT) DISTRIBUTED BY HASH (col1) ROLLUP (``r1``(``col2``))` (single backticks; doubled here only for Markdown)
   - `CREATE TABLE foo (col1 BIGINT, col2 BIGINT) DISTRIBUTED BY HASH (col1) ROLLUP (r1(col2) FROM base_index)`
   - `CREATE TABLE foo (col1 BIGINT, col2 BIGINT) DISTRIBUTED BY HASH (col1) ROLLUP (r1(col2) PROPERTIES ('storage_type'='column'))`
   - `CREATE TABLE foo (col1 BIGINT, col2 BIGINT) DISTRIBUTED BY HASH (col1) ROLLUP (r1(col2) FROM base_index PROPERTIES ('k'='v'))`

   The generated StarRocks SQL must not raise when generating with `unsupported_level=ErrorLevel.RAISE`.

2. Dialects that have no such feature drop the clause (it is an unsupported property for them). `CREATE TABLE foo (col1 BIGINT, col2 BIGINT) ROLLUP (r1(col1, col2), r2(col1))` read as StarRocks is `CREATE TABLE foo (col1 BIGINT, col2 BIGINT)` in `spark`, `duckdb` and `postgres`.

3. Existing uses of `ROLLUP` (`GROUP BY ROLLUP (...)`, `WITH ROLLUP`) are unaffected.

Interface contract (checked by the tests)

- A `CREATE TABLE` statement with a `ROLLUP (...)` property parses to `exp.Create`, not `exp.Command`, and without logging a warning. The names of new expression classes are up to you.
