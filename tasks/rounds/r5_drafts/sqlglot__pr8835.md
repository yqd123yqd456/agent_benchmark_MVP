Parser: support the `PER (...)` modifier on aggregate function calls

Some engines (measure / semantic-view SQL) allow a function call to be followed by `PER (dimension, ...)`, which sets the grain at which the call is evaluated:

```sql
AVG(AGG(revenue) PER (customer))
```

SQLGlot cannot parse this today. It must be supported by the base parser and generator (default dialect, hence all dialects that do not override it).

Expected behaviour

1. A function call may be followed by `PER (<expr>, <expr>, ...)` with a parenthesized, comma-separated, non-empty list of expressions. The modifier comes after everything else that belongs to the call, i.e. after `FILTER(...)` and after an `OVER` clause (named window or window specification), and binds to the whole of it. It is generated as ` PER (a, b)`: one space before `PER`, one space before the parenthesis, items separated by `, `. These expressions round-trip unchanged with the default dialect:

   - `AVG(SUM(x) PER (c, d))`
   - `SUM(x) FILTER(WHERE y > 0) PER (c)`
   - `SUM(x) OVER w PER (c)`
   - `AVG(LAG(AGG(revenue)) OVER (PARTITION BY customer ORDER BY year) PER (customer))`
   - `LAG(AVG(AGG(revenue) PER (customer))) OVER (ORDER BY year)`
   - `AVG(AVG(AGG(x) PER (c)) PER (d))` (nesting)

2. `PER` is not a reserved word. It is the modifier only when it directly follows a function call and is directly followed by `(`. Otherwise it stays an ordinary identifier: `SELECT per FROM t` selects a column, and `SELECT SUM(x) per FROM t` is an alias and is generated as `SELECT SUM(x) AS per FROM t`.

Interface contract (checked by the tests)

- New expression class `exp.Per` (importable as `sqlglot.exp.Per`): `this` is the expression the modifier is attached to, `expressions` is the list in the parentheses; both are required.
- The node wraps its operand, so it sits where the operand would be:
  - `parse_one("AVG(AGG(revenue) PER (customer))").this` is an `exp.Per`;
  - in `AVG(LAG(AGG(revenue)) OVER (PARTITION BY customer ORDER BY year) PER (customer))`, the argument of `AVG` is an `exp.Per` whose `this` is the `exp.Window`;
  - `LAG(AVG(AGG(revenue) PER (customer))) OVER (ORDER BY year)` is an `exp.Window`, and `window.this.this.this` (window -> `LAG` -> `AVG` -> its argument) is an `exp.Per`;
  - in `AVG(AVG(AGG(x) PER (c)) PER (d))`, `tree.this` is an `exp.Per` and `tree.this.this.this` (the argument of the inner `AVG`) is an `exp.Per`.
