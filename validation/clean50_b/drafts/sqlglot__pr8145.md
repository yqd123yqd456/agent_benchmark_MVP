Executor: `LENGTH` / `CHAR_LENGTH` are not implemented

The Python executor (`sqlglot.executor.execute`) cannot evaluate the string length function: any query that calls `LENGTH(...)` fails with an `ExecuteError` ("name 'LENGTH' is not defined") instead of returning rows. `CHAR_LENGTH(...)` is the same function in sqlglot and fails the same way.

```python
from sqlglot.executor import execute

tables = {"t": [{"s": "abc"}, {"s": ""}, {"s": None}]}
execute("SELECT LENGTH(s) FROM t", tables=tables).rows
# expected: [(3,), (0,), (None,)]
```

Expected behaviour (as in PostgreSQL)

- `LENGTH(s)` returns the number of characters of the string `s`; the empty string has length 0.
- `LENGTH(NULL)` is NULL.
- `CHAR_LENGTH(s)` gives the same results as `LENGTH(s)`.
- The function works wherever an expression is allowed (select list, `WHERE`, ...); other string functions are unchanged.
