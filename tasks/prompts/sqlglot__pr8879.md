`is_int` raises `ValueError` for number literals that cannot be converted to a Python number

`Expression.is_int` is a boolean property, but for some number literals it raises instead of answering. The typical case is an exponent larger than Python's `decimal.MAX_EMAX`:

```python
import decimal
from sqlglot import exp

exp.Literal.number(f"1E{decimal.MAX_EMAX + 1}").is_int
# ValueError; expected: False
```

Because `is_int` is used internally, the same `ValueError` escapes from type annotation and from parsing array subscripts in dialects that adjust array indexes (PostgreSQL, DuckDB).

Expected behaviour

- `is_int` never raises for a number literal. It returns `False` whenever the literal is not an integer, including when its text cannot be converted to a Python number at all (an exponent above `decimal.MAX_EMAX`, or malformed number text such as `0.1.2`).
- `sqlglot.optimizer.annotate_types.annotate_types` types a number literal with such an oversized exponent as `DOUBLE`, without error.
- A query that uses such a literal as an array subscript parses and is generated back unchanged in the same dialect; for example with `dialect="duckdb"` (and likewise `"postgres"`) `SELECT arr[1E<MAX_EMAX + 1>]` round-trips to the identical string.
- Unchanged: `is_int` is still `True` for integer literals such as `12` and `False` for `1.5` and for strings.
