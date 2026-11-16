DuckDB: support overloaded macros in `CREATE MACRO`

DuckDB lets one `CREATE MACRO` statement define several overloads of a macro, each with its own parameter list and body, separated by commas (https://duckdb.org/docs/stable/sql/statements/create_macro#overloading):

```sql
CREATE MACRO add_x (a, b) AS a + b, (a, b, c) AS a + b + c
```

sqlglot's DuckDB dialect does not parse this form.

Expected behaviour (read and write dialect `duckdb`)

- Overloaded scalar macros round-trip unchanged, written as `CREATE MACRO name (params) AS body, (params) AS body, ...` with one space between the macro name and the first parameter list. This includes `CREATE OR REPLACE MACRO`, more than two overloads, and typed parameters, e.g. `CREATE MACRO foo (a TINYINT) AS a + 1, (a INT) AS a + 2`.
- Overloaded table macros round-trip unchanged: `CREATE MACRO tbl (a) AS TABLE (SELECT a AS x), (a, b) AS TABLE (SELECT a AS x, b AS y)`.
- A macro body may be a comparison. `CREATE MACRO foo(a TINYINT) AS a = 127` (single definition) and `CREATE MACRO is_maximal (a TINYINT) AS a = 127, (a INT) AS a = 2147483647` (overloaded) must round-trip; the `name = value` body must not be consumed as a property of the statement.
- Macros with a single definition keep their current output.

Interface contract (checked by the tests)

- There is an expression class `exp.MacroOverloads`. For an overloaded macro, the `expression` of the resulting `exp.Create` node is an `exp.MacroOverloads` whose `expressions` list has one node per overload, in source order.
- Each overload node stores whether it is a table macro in its `is_table` argument: `overload.args.get("is_table")` is truthy for `AS TABLE ...` overloads.
- For an overloaded macro the parameters live on the overload nodes, not on the function signature: `create.this.args.get("expressions")` is `None`.
