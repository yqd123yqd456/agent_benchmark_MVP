DuckDB: `IGNORE NULLS` / `RESPECT NULLS` written after `ORDER BY` inside a function call cannot be parsed

DuckDB accepts the null-treatment modifier after the `ORDER BY` clause inside the parentheses of a function call:

```sql
SELECT LAST_VALUE(x ORDER BY x IGNORE NULLS) OVER (ORDER BY x) FROM t
```

sqlglot raises a `ParseError` for this statement (with any read dialect), and likewise for the `RESPECT NULLS` form.

Expected behaviour

1. Parsing: inside a function call's parentheses, `IGNORE NULLS` or `RESPECT NULLS` is accepted after the `ORDER BY` clause as well as directly after the argument (the form that already works, `LAST_VALUE(x IGNORE NULLS ORDER BY x)`, must keep working).

2. DuckDB output: when a function call has both an `ORDER BY` and a null-treatment modifier, DuckDB writes the modifier after the `ORDER BY`, inside the parentheses. These must round-trip unchanged with `read="duckdb", write="duckdb"`:

   - `SELECT LAST_VALUE(x ORDER BY x IGNORE NULLS) OVER (ORDER BY x) FROM t`
   - `SELECT LAST_VALUE(x ORDER BY x RESPECT NULLS) OVER (ORDER BY x) FROM t`

3. Other dialects keep their current placement of the modifier. For example, the first statement above read as DuckDB is written
   - to BigQuery as `SELECT LAST_VALUE(x IGNORE NULLS ORDER BY x) OVER (ORDER BY x NULLS LAST) FROM t` (modifier before `ORDER BY`),
   - to Snowflake as `SELECT LAST_VALUE(x ORDER BY x) IGNORE NULLS OVER (ORDER BY x) FROM t` (modifier outside the parentheses).

Everything that DuckDB generates today for function calls without this combination must stay as it is, e.g. `SELECT LAST_VALUE(x IGNORE NULLS) OVER (ORDER BY x) FROM t` round-trips unchanged.
