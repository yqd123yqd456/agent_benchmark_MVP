DuckDB: `MIN(x, n)` and `MAX(x, n)` are top-n aggregates and must not be treated as multi-value MIN/MAX

In DuckDB, `MIN(arg, n)` and `MAX(arg, n)` are aggregates that return a list with the `n` smallest / largest values of `arg`. sqlglot currently stores the second argument as just another value of a variadic `MIN`/`MAX`, so the count is indistinguishable from a value, other dialects silently generate a different function, and the result type is wrong.

Expected behaviour

- DuckDB round trip: `SELECT MIN(x, 2) FROM t` and `SELECT MAX(x, 2) FROM t` are generated unchanged for DuckDB. The same holds in combination with `DISTINCT` (`MIN(DISTINCT x)`, `MIN(DISTINCT x, 2)`), with an `ORDER BY` inside the call (`MIN(x, 2 ORDER BY x)`), with `FILTER(WHERE ...)` and with `OVER (...)`. Parsing the generated DuckDB SQL again must give a tree equal to the first one.
- One-argument `MIN(x)` / `MAX(x)` keep working as before in every dialect.
- The count has no equivalent in dialects without top-n `MIN`/`MAX` (for example Postgres, Snowflake, SQLite). When a DuckDB top-n call is generated for such a dialect:
  - with `unsupported_level=ErrorLevel.RAISE` an `UnsupportedError` is raised;
  - with the default level the generator logs a warning that contains the text `Argument 'count' is not supported`, and the call is still written with both arguments, e.g. `SELECT MIN(x, 2) FROM t`.
- Type annotation (`sqlglot.optimizer.annotate_types.annotate_types(..., dialect="duckdb")`): without a count the type is the type of the argument (`MIN(1)` is `INT`, `MAX('a')` is `VARCHAR`); with a count it is an array of that type (`MIN(1, 2)` is `ARRAY<INT>`, `MAX('a', 2)` is `ARRAY<VARCHAR>`).

Interface contract (checked by the tests)

- `exp.Min` and `exp.Max` have an optional argument named `count`.
- When DuckDB parses `MIN(x, n)` / `MAX(x, n)`, the node has `this` = `x`, `args["count"]` = `n` (for `MIN(x, 2)` it equals `exp.Literal.number(2)`), and its `expressions` argument is empty.

```python
import sqlglot
from sqlglot import exp

node = sqlglot.parse_one("SELECT MIN(x, 2) FROM t", read="duckdb").find(exp.Min)
node.args["count"]      # the literal 2
node.expressions        # empty
```
