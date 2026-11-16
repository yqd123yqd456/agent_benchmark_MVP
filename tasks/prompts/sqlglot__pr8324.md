Optimizer: `simplify` moves MONTH/QUARTER/YEAR intervals across a comparison even when that changes the result

`sqlglot.optimizer.simplify.simplify` rewrites `x + <interval> <op> <date literal>` to `x <op> <date literal - interval>`. For month-based intervals this is not always an equivalent predicate, because month arithmetic clamps to the end of the month (Dec 29, Dec 30 and Dec 31 plus two months are all Feb 29 in 2024):

```sql
SELECT d FROM (VALUES (DATE '2023-12-29'), (DATE '2023-12-30'), (DATE '2023-12-31')) t(d)
WHERE d + INTERVAL '2' MONTH = DATE '2024-02-29';   -- 3 rows
```

```python
from sqlglot import parse_one
from sqlglot.optimizer.simplify import simplify

simplify(parse_one("x + INTERVAL '2' MONTH = CAST('2024-02-29' AS DATE)")).sql()
# now:      "x = CAST('2023-12-29' AS DATE)"      (matches 1 row)
# expected: "x + INTERVAL '2' MONTH = CAST('2024-02-29' AS DATE)"   (left unchanged)
```

Expected behaviour

- An interval whose unit is `MONTH`, `QUARTER` or `YEAR` is moved to the other side of the comparison only when the move is exact, i.e. when the equation `x ± interval = literal` has exactly one solution. With `moved` being the value the simplifier would put on the right-hand side (the literal with the interval taken away again, with end-of-month clamping), the move is exact when applying the original operation to `moved` gives back the literal, and applying it to the day after `moved` does not.
  - `x + INTERVAL '2' MONTH = CAST('2024-03-31' AS DATE)` still becomes `x = CAST('2024-01-31' AS DATE)` (only Jan 31 maps to Mar 31).
  - `x + INTERVAL '1' YEAR = CAST('2025-02-28' AS DATE)` is left unchanged (Feb 28 and Feb 29 of 2024 both map to it).
  - `x - INTERVAL '1' MONTH = CAST('2023-05-31' AS DATE)` is left unchanged (no date maps to it: Jun 30 minus one month is May 30).
- "Left unchanged" means the comparison is returned as written.
- The same test decides for every comparison operator (`=`, `<>`, `<`, `<=`, `>`, `>=`), for addition and subtraction, for the function forms (`DATE_ADD(x, 1, MONTH)`, `DATE_SUB(...)`), and for `DATE` as well as `DATETIME` literals (for a `DATETIME` the time of day is carried along; "the day after" is still one day later).
- Intervals in other units (`DAY`, `WEEK`, ...) are always moved, as before: `x + INTERVAL '10' DAY = CAST('2024-02-29' AS DATE)` becomes `x = CAST('2024-02-19' AS DATE)`.
