Optimizer (Snowflake): the output columns of `SPLIT_TO_TABLE` are not known during qualification

Snowflake's table function `SPLIT_TO_TABLE(<string>, <delimiter>)` returns three columns named `SEQ`, `INDEX` and `VALUE`. The optimizer does not know these names, so a query that reads them cannot be qualified:

```python
from sqlglot import parse_one
from sqlglot.optimizer.qualify import qualify

qualify(parse_one("SELECT value FROM TABLE(SPLIT_TO_TABLE('a.b', '.'))", read="snowflake"), dialect="snowflake").sql("snowflake")
# actual:   sqlglot.errors.OptimizeError (unknown column VALUE)
# expected: SELECT "_0"."VALUE" AS "VALUE" FROM TABLE(SPLIT_TO_TABLE('a.b', '.')) AS "_0"("SEQ", "INDEX", "VALUE")
```

Expected behaviour

- In the Snowflake dialect, table qualification (`sqlglot.optimizer.qualify_tables.qualify_tables`, also as part of `qualify`) attaches the default column names `SEQ, INDEX, VALUE` as the column alias list of a `SPLIT_TO_TABLE` source that has no column aliases of its own, in the same way it already does for `LATERAL FLATTEN(...)`. The names are normalized like any unquoted Snowflake identifier (upper case).
- This applies to both ways of using the function as a source, `TABLE(SPLIT_TO_TABLE(...))` and `LATERAL SPLIT_TO_TABLE(...)`, correlated or not:

```python
from sqlglot.optimizer.qualify_tables import qualify_tables

def qt(sql):
    return qualify_tables(parse_one(sql, read="snowflake"), dialect="snowflake").sql("snowflake")

qt("SELECT value FROM TABLE(SPLIT_TO_TABLE('a.b', '.'))")
# SELECT value FROM TABLE(SPLIT_TO_TABLE('a.b', '.')) AS _0(SEQ, INDEX, VALUE)
qt("SELECT s.index, s.value FROM t, LATERAL SPLIT_TO_TABLE(t.a, '.') AS s")
# SELECT s.index, s.value FROM t AS T, LATERAL SPLIT_TO_TABLE(t.a, '.') AS s(SEQ, INDEX, VALUE)
```

- A table alias given by the user is kept and only receives the column list; without an alias the source gets the usual generated alias (`_0`, ...), as other unaliased sources do.
- Column aliases given by the user are kept unchanged: `... LATERAL SPLIT_TO_TABLE(t.a, '.') AS s(x, y, v)` stays `AS s(x, y, v)`.
- With the column names known, column qualification and star expansion work for these sources, e.g. `SELECT * FROM t, LATERAL SPLIT_TO_TABLE(t.a, '.') AS s` with a schema for `t` expands to the columns of `t` followed by `"S"."SEQ"`, `"S"."INDEX"`, `"S"."VALUE"`.
- Qualification of other sources and other dialects is unchanged.
