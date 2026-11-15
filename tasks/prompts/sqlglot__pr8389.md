Optimizer `simplify` drops required parentheses when it collapses a constant CASE or IF

When `sqlglot.optimizer.simplify.simplify` replaces a `CASE` / `IF` expression whose condition is constant with the selected branch, the branch is inserted into the surrounding expression without parentheses. If the branch is itself an operator expression, the result has a different meaning.

```python
from sqlglot import parse_one
from sqlglot.optimizer.simplify import simplify
print(simplify(parse_one("x * CASE WHEN FALSE THEN NULL ELSE a - b END")).sql())
# expected: x * (a - b)        (currently the grouping of `a - b` is lost)
```

Expected results of `simplify` (input -> output):

- `x * CASE WHEN FALSE THEN NULL ELSE a - b END` -> `x * (a - b)`
- `x * (CASE WHEN 1 IS NULL THEN NULL ELSE 1 - b END)` -> `x * (1 - b)`
- `x - CASE WHEN TRUE THEN a + b ELSE c END` -> `x - (a + b)`
- `CASE WHEN FALSE THEN NULL ELSE a - b END * x` -> `(a - b) * x`
- `x / CASE WHEN FALSE THEN 1 ELSE a * b END` -> `x / (a * b)`
- `x + CASE WHEN TRUE THEN a * b ELSE c END` -> `x + a * b` (no parentheses needed here)
- `x * IF(TRUE, a - b, c)` -> `x * (a - b)`
- `x * IF(FALSE, c, a - b)` -> `x * (a - b)`
- `x * CASE WHEN TRUE THEN IF(FALSE, c, a - b) ELSE c END` -> `x * (a - b)`
- `CASE WHEN TRUE THEN NOT p ELSE FALSE END || 'x'` -> `(NOT p) || 'x'`
- `IF(FALSE, FALSE, NOT p) || 'x'` -> `(NOT p) || 'x'`
- `NOT CASE WHEN TRUE THEN a AND b ELSE c END` -> `NOT a OR NOT b`
- `-CASE WHEN TRUE THEN a + b ELSE c END` -> `-(a + b)`

Existing simplifications must keep producing the same output as before.
