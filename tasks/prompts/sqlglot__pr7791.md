Optimizer: `simplify` gives wrong results for `constant - x <op> constant`

`sqlglot.optimizer.simplify.simplify` isolates the variable of a comparison when the other operands are numeric constants, e.g. `x + 1 = 3` becomes `x = 2`. When the variable is the right operand of a subtraction, the result is wrong: the subtraction is treated as if its operands could be swapped, so the sign is lost and inequalities are not reversed.

```python
from sqlglot import parse_one
from sqlglot.optimizer.simplify import simplify

simplify(parse_one("5 - x > 2")).sql()   # now 'x > 7',  expected 'x < 3'
simplify(parse_one("1 = 0 - a")).sql()   # now 'a = 1',  expected 'a = -1'
```

Expected behaviour

- `c1 - x <op> c2`, where `c1` and `c2` are numeric constants and `x` is not, is rewritten to the mathematically equivalent comparison with `x` alone on the left and the folded constant `c1 - c2` on the right. Because `x` is subtracted, the direction of an inequality is reversed (`<` ↔ `>`, `<=` ↔ `>=`); `=` and `<>` keep their operator: `10 - y >= 4` becomes `y <= 6`, `7 - x <> 2` becomes `x <> 5`.
- The same applies when the constant is the left operand of the comparison (`c2 <op> c1 - x`); the result is again written with the variable on the left: `4 <= 10 - y` becomes `y <= 6`, `2 > 5 - x` becomes `x > 3`.
- All six comparison operators (`=`, `<>`, `<`, `<=`, `>`, `>=`) are covered in both orientations.
- Cases that are already correct do not change: `x - 10 > 4` is still `x > 14`, `10 + y > 4` is still `y > -6`, `x + 1 = 3` is still `x = 2`.
