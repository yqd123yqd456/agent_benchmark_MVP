Parser: `COLLATE` attached to a type is not supported inside nested types and in `CAST`

Several engines allow a collation on a string type wherever a type can be written, not only in a column definition. sqlglot handles `col STRING COLLATE ...` in a column definition, but not a collation on a type that is nested inside another type or used as the target of a `CAST`.

Expected behaviour

- Databricks, element and value types of nested types (round trip, read and write `databricks`):
  - `CREATE TABLE foo (my_arr ARRAY<STRING COLLATE UTF8_BINARY>)`
  - `CREATE TABLE foo (m MAP<STRING, STRING COLLATE UTF8_BINARY>)`
- `CAST` target types (round trip in the same dialect):
  - Databricks: `SELECT CAST('a' AS STRING COLLATE UTF8_BINARY)`
  - Postgres, with a quoted collation name: `CAST('a' AS TEXT COLLATE "de_DE")`
- The collation stays attached to the type when the dialect rewrites the type. In Spark, `CHAR(n)` and `VARCHAR(n)` in a cast are written as `STRING`, and the collation must be kept:
  - Spark to Spark: `SELECT CAST('a' AS CHAR(10) COLLATE UTF8_BINARY)` -> `SELECT CAST('a' AS STRING COLLATE UTF8_BINARY)`
  - Postgres to Spark: `SELECT CAST('a' AS VARCHAR COLLATE foo)` -> `SELECT CAST('a' AS STRING COLLATE foo)`

Existing handling of `COLLATE` in column definitions and of the `expr COLLATE name` operator must not change.
