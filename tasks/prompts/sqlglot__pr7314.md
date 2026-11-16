Snowflake to DuckDB: `LIKE`/`ILIKE` `ANY`/`ALL` with a single pattern raises an error

Snowflake allows a quantified pattern match such as `x ILIKE ANY ('a', 'b')` or `x LIKE ALL ('a', 'b')`. DuckDB has no such syntax, so sqlglot expands it into individual comparisons joined with `OR` (for `ANY`) or `AND` (for `ALL`). This works when the list has two or more patterns, but when it has exactly one pattern, generating DuckDB SQL raises an exception instead of producing a query:

```python
import sqlglot
sqlglot.transpile("SELECT foo ILIKE ANY ('bar') FROM baz", read="snowflake", write="duckdb")
# raises
```

Expected behaviour

A single-element list is legal and must be written for DuckDB as one plain comparison with that element, keeping the operator (`LIKE` or `ILIKE`) and dropping the quantifier and the parentheses. This holds for all four combinations of `LIKE`/`ILIKE` with `ANY`/`ALL`. The tests compare exact SQL strings:

- `SELECT foo ILIKE ANY ('bar') FROM baz` -> `SELECT foo ILIKE 'bar' FROM baz`
- `SELECT c LIKE ALL ('a%') FROM t` -> `SELECT c LIKE 'a%' FROM t`

Unchanged behaviour

- Lists with two or more patterns are expanded as before, e.g. `'abc' LIKE ANY ('%a%', '%b%')` -> `'abc' LIKE '%a%' OR 'abc' LIKE '%b%'`.
- Snowflake to Snowflake keeps the quantified form exactly as Snowflake already prints it, including for one element: `ILIKE ANY('%a%')` (no space after `ANY`) and `LIKE ALL ('%a%')` (space after `ALL`).
