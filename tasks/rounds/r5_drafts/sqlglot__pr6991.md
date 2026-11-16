ClickHouse: `PRIMARY KEY tuple()` and other function-call primary keys in `CREATE TABLE` are parsed as a named primary key

In ClickHouse the `PRIMARY KEY` clause that follows the engine of a `CREATE TABLE` statement takes an expression, which need not be parenthesized: a column (`PRIMARY KEY id`), a function call (`PRIMARY KEY cityHash64(a)`) or the empty key `PRIMARY KEY tuple()`.

sqlglot also supports the MySQL form `PRIMARY KEY <index name> (<columns>)`, in which a name precedes the parenthesized column list. This form is currently accepted by every dialect, so in ClickHouse a function call after `PRIMARY KEY` is taken for "key named `tuple` with an empty column list" (or "key named `cityHash64` with the column `a`") and the statement is not reproduced correctly.

Expected behaviour

With read and write dialect `clickhouse`, the expression after `PRIMARY KEY` is parsed as an expression and written in parentheses:

- `CREATE TABLE test_table (id Int32, name String) ENGINE=MergeTree PRIMARY KEY tuple()` -> `CREATE TABLE test_table (id Int32, name String) ENGINE=MergeTree PRIMARY KEY (tuple())`
- `CREATE TABLE t (a Int32, b Int32) ENGINE=MergeTree PRIMARY KEY cityHash64(a)` -> `CREATE TABLE t (a Int32, b Int32) ENGINE=MergeTree PRIMARY KEY (cityHash64(a))`

Compatibility

- `... ENGINE=MergeTree PRIMARY KEY id` is still written as `... ENGINE=MergeTree PRIMARY KEY (id)`, and the other existing ClickHouse primary-key forms keep their output.
- The named form is MySQL syntax and must keep working there: `CREATE TABLE t (a INT, b INT, PRIMARY KEY pk_name (a, b))` round-trips in `mysql`.
- Unnamed primary keys in all dialects (`PRIMARY KEY (a, b)`, column-level `PRIMARY KEY`) are unaffected.
