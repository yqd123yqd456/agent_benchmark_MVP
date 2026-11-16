Doris / StarRocks: two-argument `DATE_ADD` / `DATE_SUB` fails to parse

Doris and StarRocks accept a shorthand form of the date arithmetic functions in which the second argument is a plain number of days instead of an `INTERVAL`:

```sql
SELECT DATE_SUB(current_date(), 3)  -- same as INTERVAL 3 DAY
```

With `read="doris"` or `read="starrocks"` sqlglot rejects this with `ParseError: INTERVAL expression expected but got '3'`.

Expected behaviour

In the Doris and StarRocks dialects, `DATE_ADD`, `DATE_SUB` and their synonyms `ADDDATE` and `SUBDATE` accept a second argument that is not an `INTERVAL`; it is then a number of days. The parsed result is the same as for the explicit interval form, so the generated SQL in these dialects is exactly:

- `SELECT DATE_SUB(x, 3)` -> `SELECT DATE_SUB(x, INTERVAL 3 DAY)`
- `SELECT ADDDATE(x, 7)` -> `SELECT DATE_ADD(x, INTERVAL 7 DAY)`

`SUBDATE` is written as `DATE_SUB` in the same way. The number is kept as written (no quotes are added).

Compatibility

- The explicit interval form keeps round-tripping unchanged in both dialects, with any unit, e.g. `SELECT DATE_ADD(x, INTERVAL '3' DAY)` and `SELECT DATE_SUB(x, INTERVAL '3' MONTH)`.
- Other dialects that require an `INTERVAL` here (for example MySQL) keep their current strict behaviour.
