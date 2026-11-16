DuckDB: support table functions / table macros (`CREATE FUNCTION ... AS TABLE <query>`)

DuckDB defines table-returning functions (table macros) with `AS TABLE` followed by a query (https://duckdb.org/docs/stable/sql/statements/create_macro#table-macros):

```sql
CREATE MACRO my_table_function(a, b) AS TABLE SELECT x, y FROM (VALUES (a, b)) AS tbl(x, y)
```

The `duckdb` dialect handles scalar macros (`CREATE FUNCTION add(a, b) AS a + b`) but not this form. Read dialect is `duckdb` unless stated otherwise.

Expected behaviour

1. `CREATE [OR REPLACE] FUNCTION|MACRO name(params) AS TABLE <query>` is parsed as a regular create statement, not as an opaque command and without a warning, and DuckDB generates it back unchanged, with the keyword (`FUNCTION` or `MACRO`) that was written. Parameters may be untyped or typed. These round-trip:

   - `CREATE FUNCTION my_table_function(a, b) AS TABLE SELECT x, y FROM (VALUES (a, b)) AS tbl(x, y)`
   - `CREATE MACRO my_table_function(a, b) AS TABLE SELECT x, y FROM (VALUES (a, b)) AS tbl(x, y)`
   - `CREATE OR REPLACE FUNCTION func(a INT, b FLOAT) AS TABLE SELECT a`

2. The statement carries the information that the function returns a table, so that it can be transpiled to Databricks, whose SQL table functions are written `RETURNS TABLE RETURN <query>`:

   `CREATE OR REPLACE FUNCTION func(a INT, b FLOAT) AS TABLE SELECT a` -> Databricks: `CREATE OR REPLACE FUNCTION func(a INT, b FLOAT) RETURNS TABLE RETURN SELECT a`

3. Scalar functions and macros keep working as before, e.g. `CREATE MACRO add(a, b) AS a + b` round-trips, and `SELECT FUNCTION` / `SELECT MACRO` (the words used as column names) still parse.

Interface contract (checked by the tests)

- `parse_one("CREATE MACRO my_table_function(a, b) AS TABLE SELECT ...", read="duckdb")` returns an `exp.Create` (for `FUNCTION` as well).
