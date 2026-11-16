MySQL: `TIMESTAMPADD(unit, n, expr)` is not understood and cannot be transpiled

MySQL's `TIMESTAMPADD(unit, interval, datetime_expr)` adds an interval to a date or datetime value. The MySQL dialect currently treats it as an unknown function, so it is copied unchanged into other dialects, where it either does not exist or has a different meaning.

Expected behaviour

Reading with `read="mysql"`, `TIMESTAMPADD(unit, n, expr)` must be understood as a timestamp addition of `n` units to `expr` and be generated as follows:

- MySQL: `DATE_ADD(expr, INTERVAL n UNIT)`
- DuckDB: when `expr` is a string literal it is cast to `TIMESTAMP` (not to `DATE`, so that the time part is not truncated) and the interval is added
- Postgres: `expr + INTERVAL 'n UNIT'`

Examples (`read="mysql"`):

| input | write | output |
|---|---|---|
| `SELECT TIMESTAMPADD(MONTH, 1, '2024-01-31')` | mysql | `SELECT DATE_ADD('2024-01-31', INTERVAL 1 MONTH)` |
| same | duckdb | `SELECT CAST('2024-01-31' AS TIMESTAMP) + INTERVAL 1 MONTH` |
| same | postgres | `SELECT '2024-01-31' + INTERVAL '1 MONTH'` |
| `SELECT TIMESTAMPADD(SECOND, 30, '2024-01-01 12:00:00')` | duckdb | `SELECT CAST('2024-01-01 12:00:00' AS TIMESTAMP) + INTERVAL 30 SECOND` |
| same | postgres | `SELECT '2024-01-01 12:00:00' + INTERVAL '30 SECOND'` |

The same rules apply to the other units. Existing behaviour of `DATE_ADD`, `DATE_SUB` and `TIMESTAMPDIFF` in MySQL and of date arithmetic in the other dialects must not change (for example MySQL `DATE_ADD('2024-01-31', INTERVAL 1 MONTH)` still becomes `CAST('2024-01-31' AS DATE) + INTERVAL '1' MONTH` in DuckDB).

Interface contract

- The MySQL parser produces an `exp.TimestampAdd` node for `TIMESTAMPADD`, with `this` = the datetime expression, `expression` = the amount and `unit` = the unit (the same layout as the existing `exp.TimestampDiff` mapping uses).
