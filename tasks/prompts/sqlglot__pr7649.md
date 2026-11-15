T-SQL: support the `FOR JSON` query clause

sqlglot parses T-SQL's `FOR XML` query modifier but not `FOR JSON`, so queries that shape their result as JSON cannot be parsed in the `tsql` dialect.

Grammar to support (see Microsoft's "Format query results as JSON with FOR JSON"):

```
FOR JSON { AUTO | PATH } [ , ROOT [ ('name') ] ] [ , INCLUDE_NULL_VALUES ] [ , WITHOUT_ARRAY_WRAPPER ]
```

SQL Server accepts the modifiers after the mode in any order.

Expected behaviour:

- In the `tsql` dialect, queries with a `FOR JSON` clause round-trip unchanged, with the modifiers kept in the order they were written, e.g. `SELECT * FROM t FOR JSON PATH, ROOT('RootName'), INCLUDE_NULL_VALUES`. This also holds when the clause is inside a subquery or a derived table.
- With `pretty=True` the clause is laid out the way `FOR XML` already is: `FOR JSON` on its own line, followed by one indented option per line, separated by commas.
- Other dialects do not have this clause: like `FOR XML` today, it is dropped when writing them (with the usual unsupported warning), e.g. `SELECT * FROM t FOR JSON AUTO` is written as `SELECT * FROM t` for Postgres and DuckDB.
- The bare T-SQL modifier `FOR BROWSE`, which takes no options, also round-trips: `SELECT * FROM t FOR BROWSE`.
