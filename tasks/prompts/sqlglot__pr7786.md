Exasol: the separator argument of `LISTAGG` is folded into the value

With `read="exasol"`, sqlglot treats `LISTAGG` like MySQL's `GROUP_CONCAT`: in `LISTAGG(expr, sep)` the second argument is concatenated to the value instead of being the separator.

```python
>>> import sqlglot
>>> sqlglot.parse_one("SELECT LISTAGG(x, ',') WITHIN GROUP (ORDER BY y) FROM t", read="exasol")
# value is CONCAT(x, ','), there is no separator   <-- wrong
```

Oracle, Snowflake, Trino and DuckDB parse the same SQL with `x` as the value and `','` as the separator.

Expected behaviour

In the Exasol dialect the second argument of `LISTAGG` is the separator, as in the other dialects, and the call is generated back in the same shape. Read and written as Exasol, this must round-trip unchanged, character for character:

`SELECT LISTAGG(x, ',') WITHIN GROUP (ORDER BY y) FROM t`

The same statement read as Oracle or Snowflake and written as Exasol already gives exactly that text and must keep doing so.

An `ON OVERFLOW` clause after the separator, inside the parentheses, must also be accepted and kept verbatim: `ON OVERFLOW ERROR`, and `ON OVERFLOW TRUNCATE '<filler>'` followed by `WITH COUNT` or `WITHOUT COUNT`. For example `LISTAGG(x, ',' ON OVERFLOW ERROR) WITHIN GROUP (ORDER BY y)` round-trips unchanged.

Exasol's `GROUP_CONCAT`, which uses the `SEPARATOR` keyword, keeps its current behaviour (`GROUP_CONCAT(x SEPARATOR ',')` is still written as `LISTAGG(x, ',')`).
