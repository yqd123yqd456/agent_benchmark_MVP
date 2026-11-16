Snowflake: parse `DROP ICEBERG TABLE` (and the `RESTRICT` option of `DROP`) into a structured `DROP` statement

Snowflake's `DROP ICEBERG TABLE [IF EXISTS] <name> [CASCADE | RESTRICT]` is not understood: the statement falls back to an opaque `exp.Command` (with a warning), so it cannot be inspected or transpiled. In addition, the `RESTRICT` option of a `DROP` statement is not supported at all: `DROP TABLE t RESTRICT` raises a `ParseError`.

Expected behaviour

1. `DROP ICEBERG TABLE ...` is parsed into an `exp.Drop` of kind `TABLE`, in every dialect. These must round-trip unchanged in Snowflake:

   - `DROP ICEBERG TABLE t`
   - `DROP ICEBERG TABLE IF EXISTS t`
   - `DROP ICEBERG TABLE t RESTRICT`
   - `DROP ICEBERG TABLE IF EXISTS t RESTRICT`

2. `RESTRICT` is accepted in the position where `CASCADE` is accepted (after the object name, the two are alternatives) and is generated in the same position: `DROP TABLE t RESTRICT` round-trips. `CASCADE` keeps working as before.

3. `ICEBERG` is only meaningful for tables. `DROP ICEBERG <other kind> ...` (for example `DROP ICEBERG VIEW t`) keeps the current behaviour: it is parsed as an `exp.Command`.

4. Dialects generate the `ICEBERG` keyword by default. DuckDB has no such syntax and omits it: Snowflake `DROP ICEBERG TABLE t` is written to DuckDB as `DROP TABLE t`.

Interface contract (checked by the tests)

- `exp.Drop` has two new optional arguments: `iceberg`, truthy when the `ICEBERG` keyword was present, and `restrict`, truthy when `RESTRICT` was given. So `parse_one("DROP ICEBERG TABLE t", read="snowflake").args["iceberg"]` is truthy and `parse_one("DROP ICEBERG TABLE t RESTRICT", read="snowflake").args["restrict"]` is truthy.
