Spark: `CREATE TABLE ... USING <source> OPTIONS (...)` loses or rejects the data source options

Spark SQL (and Databricks) accept a data source option list after `USING <source>` in `CREATE TABLE`:

```sql
CREATE TABLE t (a INT) USING parquet OPTIONS (path = 's3://b/t')
```

The dialects `spark2`, `spark` and `databricks` have no representation for this clause. Depending on its spelling the statement currently fails with a `ParseError` or comes out without the normalisation described below, and it is written unchanged to dialects that do not support the clause. It must be parsed into the syntax tree and generated again.

Accepted input (all three dialects)

`OPTIONS ( key [=] value [, key [=] value ...] )`

- A key is a plain name (`path`, `maxColumns`), a string literal (`'path'`, `'parquet.bloom.filter.enabled'`) or a backtick-quoted identifier (`` `path` ``).
- The `=` between key and value is optional: `OPTIONS (path 's3://b/t')`, `OPTIONS ('path' 's3://b/t')`, `OPTIONS ('header' TRUE, maxColumns 10, 'sep' '|')`.
- A value is a literal (string, number, `TRUE`/`FALSE`).

Generated output (spark2, spark, databricks)

The clause is written directly after `USING <SOURCE>` and before `TBLPROPERTIES (...)` and before `AS SELECT ...`, in the same key/value style that these dialects already use for `TBLPROPERTIES`: every key as a single-quoted string, `=` without surrounding spaces, entries separated by `, `:

- every one of `OPTIONS (path = 's3://b/t')`, `OPTIONS ('path' 's3://b/t')`, ``OPTIONS (`path` = 's3://b/t')`` (each with or without `=`) in `CREATE TABLE t (a INT) USING parquet OPTIONS (...)` -> `CREATE TABLE t (a INT) USING PARQUET OPTIONS ('path'='s3://b/t')`
- `CREATE TABLE t (a INT) USING CSV OPTIONS (header = TRUE, maxColumns = 10, sep = '|') TBLPROPERTIES ('purpose' = 'test')` -> `CREATE TABLE t (a INT) USING CSV OPTIONS ('header'=TRUE, 'maxColumns'=10, 'sep'='|') TBLPROPERTIES ('purpose'='test')`
- `CREATE TABLE t USING PARQUET OPTIONS ('parquet.bloom.filter.enabled'='true') AS SELECT 1 AS a` round-trips unchanged.

Other dialects

The clause has no equivalent in the other dialects. Generating such a statement for a dialect that does not support it (for example `hive`) reports the clause as unsupported: with `unsupported_level=ErrorLevel.RAISE` an `UnsupportedError` is raised; with the default level the clause is dropped with the usual warning.

Compatibility

`options` remains an ordinary property name elsewhere. `CREATE TABLE t (a INT) USING PARQUET TBLPROPERTIES (options='v')` still produces `CREATE TABLE t (a INT) USING PARQUET TBLPROPERTIES ('options'='v')`, also when an `OPTIONS (...)` clause precedes it. The word `OPTIONS` starts the new clause only when it is followed by `(`.

Interface contract (checked by the tests)

- The clause is represented by a new expression class `exp.OptionsProperty` (a subclass of `exp.Property`), located among the properties of the `exp.Create` node. Its `expressions` argument is the list of entries, each an `exp.Property(this=<key>, value=<value>)`.
- A key written as a string literal is stored as a string literal, so for `OPTIONS ('path'='s3://b/t')` the list equals `[exp.Property(this=exp.Literal.string("path"), value=exp.Literal.string("s3://b/t"))]`.
