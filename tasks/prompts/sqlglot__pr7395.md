BigQuery: CAST ... FORMAT fails to parse when the format string is wrapped in parentheses

BigQuery accepts the format of a `CAST(... AS <type> FORMAT ...)` either bare or wrapped in parentheses: `FORMAT 'YYYY'` and `FORMAT ('YYYY')` are both valid. sqlglot only parses the bare form; the parenthesized one fails:

```python
import sqlglot
sqlglot.parse_one("SELECT CAST(date AS STRING FORMAT ('YYYY'))", dialect="bigquery")
# ParseError: Required keyword: 'expressions' missing for <class 'sqlglot.expressions.core.Aliases'>
```

Expected behaviour

A parenthesized format string must be parsed exactly as if the parentheses were not there, so the generated SQL is identical to what the bare form produces today. In BigQuery output:

- `SELECT CAST(date AS STRING FORMAT ('YYYY'))` -> `SELECT CAST(date AS STRING FORMAT 'YYYY')` (the parentheses are dropped).
- An `AT TIME ZONE` clause after the closing parenthesis still works: `... FORMAT ('YYYY-MM-DD') AT TIME ZONE 'UTC')` -> `... FORMAT 'YYYY-MM-DD' AT TIME ZONE 'UTC')`.
- Casts that BigQuery output already rewrites into a parse function keep doing so: `SELECT CAST(date AS TIMESTAMP FORMAT ('YYYY-MM-DD HH24:MI:SS'))` -> `SELECT PARSE_TIMESTAMP('%F %T', date)`, the same as without parentheses.

This holds wherever the cast appears (literal or column operand, inside queries with subqueries, etc.). The existing behaviour of the non-parenthesized form must not change.
