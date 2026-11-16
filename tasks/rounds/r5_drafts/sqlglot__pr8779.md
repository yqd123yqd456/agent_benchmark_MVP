Generator: text placed inside a generated string literal is not escaped

In several places the SQL generators build a string literal by putting quotes around text taken from the syntax tree (a string value, a unit, an identifier name) without escaping it. If that text contains a quote character, the generated literal ends early and the rest of the text becomes SQL, e.g. with the `tsql` dialect

```
ALTER TABLE a RENAME TO [x'; SELECT 1; --]
```

is generated as `EXEC sp_rename 'a', 'x'; SELECT 1; --'`, which is a different statement (an injection vector).

Required behaviour

Whenever a generator emits a quoted string literal, its content must be escaped exactly as that dialect escapes an ordinary string literal (the same way `exp.Literal.string(text)` is generated for the dialect: a doubled quote `''` in most dialects, `\'` in dialects whose strings use backslash escapes such as Hive, BigQuery and Snowflake). The generated SQL must parse back to one statement with the same text. All of the following cases must be fixed; SQL is shown literally (not as Python string literals).

1. Interval literals (all dialects), with and without a unit span. These must round-trip unchanged:
   - `postgres`: `SELECT INTERVAL '1'' SECOND; SELECT 1; --'` and `SELECT INTERVAL '1''; SELECT 1; --' DAY TO SECOND`
   - `snowflake`: `SELECT INTERVAL '1\' SECOND; SELECT 1; --'`

2. Presto week intervals. Presto has no `WEEK` unit, so `INTERVAL '5' WEEKS` is generated as `(5 * INTERVAL '7' DAY)`; this stays so for numeric values (and non-string values are generated as expressions). A string value that is not a number must not be pasted into that arithmetic; it is generated as a normal interval literal: `SELECT INTERVAL 'x) ; SELECT 1; --' WEEK` round-trips unchanged in `presto`.

3. `MAKE_INTERVAL` in dialects that write it as one interval string. BigQuery `SELECT MAKE_INTERVAL(1, day => '2\'; SELECT 1; --')` is
   - DuckDB: `SELECT INTERVAL '1 year 2''; SELECT 1; -- day'`
   - Snowflake: `SELECT INTERVAL '1 year, 2\'; SELECT 1; -- day'`

   (a string argument contributes its text, any other argument its generated SQL).

4. Date-difference unit in DuckDB. Redshift `SELECT DATEDIFF('x'') ; SELECT 1; --', '2020-01-01', '2025-10-12')` is DuckDB `SELECT DATE_DIFF('X'') ; SELECT 1; --', CAST('2020-01-01' AS TIMESTAMP), CAST('2025-10-12' AS TIMESTAMP))`, and that DuckDB statement round-trips in `duckdb`.

5. Exasol `DATE_TRUNC` (unit and the typed date/timestamp literal): `SELECT DATE_TRUNC('D'') ; SELECT 1; --', TIMESTAMP '2020-01-01')` round-trips in `exasol`.

6. Property names written as string keys: Hive `CREATE TABLE t (a INT) TBLPROPERTIES ('a\') ; SELECT 1; --'='1')` round-trips in `hive`.

7. SQLite date modifiers: `SELECT DATE_ADD(d, '1'') ; SELECT 1; --')` read with the default dialect is SQLite `SELECT DATE(d, '1'') ; SELECT 1; --')`.

8. T-SQL table rename: `ALTER TABLE a RENAME TO [x'; SELECT 1; --]` is `EXEC sp_rename 'a', 'x''; SELECT 1; --'` (both arguments are escaped string literals).

Output for inputs without special characters must not change (for example `INTERVAL '5' WEEKS` -> Presto `(5 * INTERVAL '7' DAY)`, `ALTER TABLE a RENAME TO b` -> T-SQL `EXEC sp_rename 'a', 'b'`).
