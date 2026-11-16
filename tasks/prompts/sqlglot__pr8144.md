Executor: `ILIKE` is not supported

The Python executor (`sqlglot.executor.execute`) evaluates `LIKE`, but a query that uses `ILIKE` or `NOT ILIKE` fails:

```python
from sqlglot.executor import execute

tables = {"t": [{"s": "Bump Version"}, {"s": "B.mp Version"}, {"s": "Add feature"}]}
execute("SELECT s FROM t WHERE s ILIKE 'bump%'", tables=tables).rows
# ExecuteError: ... name 'ILIKE' is not defined
# expected: [('Bump Version',)]
```

Expected behaviour

- `ILIKE` behaves exactly like the executor's `LIKE`, except that letter case is ignored, in the value and in the pattern alike (`'bump%'` and `'BUMP%'` select the same rows).
- As for `LIKE`: the pattern must match the whole value; `%` matches any sequence of characters (including none) and `_` exactly one character; every other character, including regular-expression metacharacters such as `.`, matches only itself. For the table above `'b.mp version'` selects only `B.mp Version`, `'b_mp version'` selects both `Bump Version` and `B.mp Version`, and `'bump'` selects nothing.
- `NOT ILIKE` is the negation: it returns the rows that `ILIKE` does not match (`s NOT ILIKE 'bump%'` gives `B.mp Version` and `Add feature`).
- A NULL operand gives NULL, so that row is selected neither by `ILIKE` nor by `NOT ILIKE`.
- `LIKE` itself stays case-sensitive: `s LIKE 'bump%'` selects nothing here.
