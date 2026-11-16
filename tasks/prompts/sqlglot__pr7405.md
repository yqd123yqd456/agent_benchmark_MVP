Optimizer: `simplify` mishandles comparisons against negative constants

`sqlglot.optimizer.simplify.simplify` does not recognise a negative numeric literal such as `-1` (a unary minus applied to a number) as a constant. When the other side of the comparison is not a plain column, for example a `CAST`, the comparison is then turned around the wrong way and range checks are simplified incorrectly:

```python
from sqlglot import parse_one
from sqlglot.optimizer.simplify import simplify

simplify(parse_one("CAST(x AS INT) < -1 AND CAST(x AS INT) >= -500")).sql()
# now:      'FALSE'
# expected: 'CAST(x AS INT) < -1 AND CAST(x AS INT) >= -500'
```

The condition is satisfiable (e.g. by -2), so it must not become `FALSE`. In other cases a conjunct is silently dropped, or an unsatisfiable range is kept.

Expected behaviour

- A negated numeric literal is a constant for the purposes of `simplify`, exactly like the positive literal. This includes repeated negation: `- -500` is the constant `500` and `- - -500` is the constant `-500` (and they are printed that way in the result).
- A comparison with the constant on the left and a non-constant expression on the right is turned around so that the constant is on the right, as already happens for positive constants (`5 < CAST(x AS INT)` gives `CAST(x AS INT) > 5`): `-5 < CAST(x AS INT)` gives `CAST(x AS INT) > -5`. A comparison that already has the constant on the right is not turned around.
- Conjunctions of such comparisons are then simplified with the usual range logic, with the same results as for positive bounds: a satisfiable range is kept, both conjuncts in the order written (after the turn-around above), and an unsatisfiable one becomes `FALSE`. `CAST(y AS INT) <= -20 AND CAST(y AS INT) > -3` gives `FALSE`; `-1 > CAST(x AS INT) AND -500 <= CAST(x AS INT)` gives `CAST(x AS INT) < -1 AND CAST(x AS INT) >= -500`.
- Bounds may mix signs and zero (`CAST(x AS INT) < 0 AND CAST(x AS INT) >= -500` stays as it is).
- Behaviour for positive constants and for plain columns is unchanged, e.g. `CAST(x AS INT) < 10 AND CAST(x AS INT) >= 5` stays as it is and `CAST(x AS INT) < 5 AND CAST(x AS INT) >= 10` is `FALSE`.
