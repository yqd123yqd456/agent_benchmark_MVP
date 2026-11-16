Snowflake: support calling a dynamically resolved function with `IDENTIFIER(...)(args)`

In Snowflake, `IDENTIFIER(<string literal | session variable | bind variable>)` can stand for an object name, including the name of a function to call (https://docs.snowflake.com/en/sql-reference/identifier-literal):

```sql
SELECT IDENTIFIER('speed_of_light')()
SELECT IDENTIFIER($my_function_name)()
SELECT IDENTIFIER('my_func')(1, 2)
```

sqlglot's Snowflake dialect does not parse a call whose function name is given by `IDENTIFIER(...)`.

Expected behaviour

- Read and write dialect `snowflake`: the three statements above round-trip unchanged, with or without arguments in the call.
- Other dialects have no equivalent of a function name resolved at run time. Generating such a call for another dialect (for example DuckDB) must be reported as unsupported: with `unsupported_level=ErrorLevel.RAISE`, an `UnsupportedError` is raised.

Existing uses of `IDENTIFIER(...)` as a table or column name must keep working.
