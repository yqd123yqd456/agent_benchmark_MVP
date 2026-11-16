ClickHouse: support arguments of the `JSON` data type

ClickHouse's `JSON` type (https://clickhouse.com/docs/sql-reference/data-types/newjson) can be written with arguments:

```sql
JSON(
    a.b UInt32,                -- type hint for a path
    SKIP a.e,                  -- path that is not stored
    SKIP REGEXP 'col[0-9]+',   -- paths that are not stored, by regular expression
    max_dynamic_paths = 2      -- setting
)
```

SQLGlot does not understand these arguments: with the `clickhouse` dialect, `SELECT CAST(val AS JSON(col1 String, SKIP col2))` is generated as the broken `SELECT CAST(val AS JSON(COL1, SKIP))`, and the other forms (`SKIP REGEXP '...'`, `name = value`, dotted paths) raise a `ParseError`.

Expected behaviour (read and write dialect `clickhouse`)

A `JSON` type may be followed by a parenthesized, comma-separated list of arguments. Each argument is one of:

- a path type hint, `<path> <type>`. The path is an identifier or a dotted path (`col1`, `col1.nested`), the type is any ClickHouse type, including another `JSON(...)` with arguments. Path and type are written back with the same spelling the ClickHouse dialect uses elsewhere (`String` stays `String`).
- `SKIP <path>`;
- `SKIP REGEXP '<pattern>'`;
- a setting `<name> = <value>` (for example `max_dynamic_paths = 2`). It is generated with spaces around `=`.

The arguments are written in their input order, separated by `, `. Keywords are case-insensitive on input and upper case on output (`skip col2` -> `SKIP col2`); whitespace and line breaks between arguments are irrelevant. An empty argument list is dropped: `JSON()` is generated as `JSON`.

These must round-trip unchanged:

- `SELECT CAST(val AS JSON(col1 String, SKIP col2))`
- `SELECT CAST(val AS JSON(col1 String, SKIP REGEXP 'col[0-9]+'))`
- `SELECT CAST(val AS JSON(col1 String, max_dynamic_paths = 2))`
- `SELECT CAST(val AS JSON(col1.nested String, SKIP col2.nested))`
- `SELECT CAST(val AS JSON(col1 String, col2 JSON(colA String, SKIP colB)))`

Normalised output:

- `SELECT CAST(val as JSON())` -> `SELECT CAST(val AS JSON)`
- `SELECT CAST(val AS JSON(col1 String, skip col2, max_dynamic_paths=2))` (also when spread over several lines) -> `SELECT CAST(val AS JSON(col1 String, SKIP col2, max_dynamic_paths = 2))`

Must be kept

A plain `JSON` type keeps working in every dialect (`SELECT CAST(val AS JSON)` round-trips in ClickHouse, Postgres, ...).

Interface contract

The tests check only the generated ClickHouse SQL. No expression class or argument name is asserted.
