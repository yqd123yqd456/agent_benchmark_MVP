DuckDB: FROM-first query fails to parse when it joins subqueries

DuckDB allows a query to start with `FROM` and put the `SELECT` list at the end. sqlglot handles this for plain tables, but raises `ParseError: Invalid expression / Unexpected token` as soon as the leading `FROM` is followed by a join whose operand is a parenthesized subquery and a trailing `SELECT` list follows:

```python
import sqlglot
sqlglot.parse_one(
    "FROM (FROM tbl_1) AS t1 POSITIONAL JOIN (FROM tbl_2) AS t2 SELECT t1.x AS x1, t2.x AS x2",
    read="duckdb",
)
```

The same query with plain tables instead of subqueries parses.

Expected behaviour

A FROM-first query with any number of joins over subqueries (any join kind, with or without `ON` conditions, subqueries themselves written FROM-first or as ordinary `SELECT`s) must parse,, and be generated in DuckDB in the usual form: the trailing `SELECT` list moves to the front, all joins are kept in order after the `FROM`, and a bare `FROM x` subquery is written as `SELECT * FROM x`. The example above must produce exactly:

```
SELECT t1.x AS x1, t2.x AS x2 FROM (SELECT * FROM tbl_1) AS t1 POSITIONAL JOIN (SELECT * FROM tbl_2) AS t2
```

FROM-first queries that already work (plain tables with joins, a single subquery without joins, no trailing `SELECT`) must keep their current output.
