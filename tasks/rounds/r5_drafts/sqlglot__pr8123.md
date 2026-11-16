SQLite: generated (computed) columns are written with `PERSISTED` or turned into `AUTOINCREMENT`

SQLite supports generated columns, `col [type] [GENERATED ALWAYS] AS (expr) [STORED | VIRTUAL]` (https://www.sqlite.org/gencol.html; `VIRTUAL` is the default). The SQLite dialect handles them wrongly: a stored computed column is generated with T-SQL's keyword `PERSISTED`, which SQLite rejects; `STORED` / `VIRTUAL` after a column without a type is not understood as the storage keyword; and `GENERATED ALWAYS AS (expr)` is treated like an identity column and rewritten to `AUTOINCREMENT`, losing the expression.

Expected behaviour (read and write `sqlite` unless stated otherwise)

Generated form: `<name> [<type>] AS (<expr>)[ STORED][ NOT NULL]`.

- A stored column is written with `STORED`; a virtual column is written without a storage keyword (an explicit `VIRTUAL` is dropped). `PERSISTED` is never written.
- The long form `GENERATED ALWAYS AS (expr)` is accepted, with or without a following `STORED` / `VIRTUAL`, and is written in the short form.
- The column type is optional. In `b AS (a * 2) STORED` the word `STORED` is the storage keyword, not a type.
- A real identity column, `GENERATED ALWAYS AS IDENTITY`, is still mapped to `AUTOINCREMENT`.
- A computed column coming from another dialect follows the same rules; T-SQL's `PERSISTED` becomes `STORED`, and a `NOT NULL` of the computed column is kept after the storage keyword.

Examples

These round-trip unchanged:

- `CREATE TABLE t (a INTEGER, b INTEGER AS (a * 2) STORED)`
- `CREATE TABLE t (a INTEGER, b INTEGER AS (a * 2))`
- `CREATE TABLE t (a INTEGER, b AS (a * 2) STORED)`
- `CREATE TABLE t (a INTEGER, b AS (a * 2))`

These are rewritten:

- `CREATE TABLE t (a INTEGER, b INTEGER GENERATED ALWAYS AS (a * 2) STORED)` -> `CREATE TABLE t (a INTEGER, b INTEGER AS (a * 2) STORED)`
- `CREATE TABLE t (a INTEGER, b INTEGER GENERATED ALWAYS AS (a * 2) VIRTUAL)` -> `CREATE TABLE t (a INTEGER, b INTEGER AS (a * 2))`
- `CREATE TABLE t (a INTEGER, b INTEGER GENERATED ALWAYS AS (a * 2))` -> `CREATE TABLE t (a INTEGER, b INTEGER AS (a * 2))`
- `CREATE TABLE t (a INTEGER PRIMARY KEY GENERATED ALWAYS AS IDENTITY)` -> `CREATE TABLE t (a INTEGER PRIMARY KEY AUTOINCREMENT)`
- read `tsql`: `CREATE TABLE t (a INT, b AS (a * 2) PERSISTED NOT NULL)` -> `CREATE TABLE t (a INTEGER, b AS (a * 2) STORED NOT NULL)`

Compatibility

Computed and generated columns of the other dialects (T-SQL `PERSISTED`, ClickHouse `MATERIALIZED` / `ALIAS`, Postgres and MySQL `GENERATED ALWAYS AS (...) STORED`, identity columns) must be parsed and generated as before.
