`Expression.alias` returns an empty string when the alias is not an identifier (Snowflake `AS :name`)

Since the 30.x refactoring of the expression classes, `Expression.alias` only works when the alias is an identifier or a table alias. Snowflake accepts a bind placeholder as a column alias; that parses to an `exp.Alias` whose alias argument is an `exp.Placeholder`, and for it `alias` is now empty. In 29.x the same call returned the placeholder's name. Tools that read output column names (column lineage, for instance) silently lose such columns.

```python
from sqlglot import parse_one

col = parse_one("SELECT a AS :x FROM t", dialect="snowflake").selects[0]
col.alias
# '' ; expected: 'x'
```

Expected behaviour

- When the alias argument of an expression is any expression node, `alias` returns that node's `name` (for a placeholder `:x` that is `x`), as it did before the refactoring.
- `alias_or_name` and `output_name` of such an aliased expression therefore return the same name instead of `''`.
- Unchanged: identifier aliases (`SELECT a AS b` gives `b`), table aliases (`FROM t AS u` gives `u`), and `''` for an expression without an alias.
