Oracle: the third argument (NLS parameter) of `TO_DATE` and `TO_TIMESTAMP` is silently dropped

Oracle's `TO_DATE(char, fmt, nlsparam)` and `TO_TIMESTAMP(char, fmt, nlsparam)` take an optional third argument, a string such as `'NLS_DATE_LANGUAGE = AMERICAN'` that sets the language used for month and day names. When sqlglot parses such a call with the Oracle dialect and generates Oracle SQL again, the third argument is lost:

```python
import sqlglot
sqlglot.transpile("SELECT TO_DATE(c, 'DD-MON-YYYY', 'NLS_DATE_LANGUAGE = AMERICAN') FROM t", read="oracle", write="oracle")[0]
# currently: SELECT TO_DATE(c, 'DD-MON-YYYY') FROM t
```

Expected behaviour

With read and write dialect `oracle`, the third argument is kept, in its position and unchanged, for both functions. These statements must round-trip exactly:

- `SELECT TO_DATE(c, 'DD-MON-YYYY', 'NLS_DATE_LANGUAGE = AMERICAN') FROM t`
- `SELECT TO_TIMESTAMP(c, 'DD-MON-YYYY', 'NLS_DATE_LANGUAGE = AMERICAN') FROM t`

Compatibility

- Calls with one or two arguments behave as before: `SELECT TO_DATE('January 15, 1989, 11:00 A.M.')` and `SELECT TO_TIMESTAMP('2024-12-12 12:12:12.000000', 'YYYY-MM-DD HH24:MI:SS.FF6')` round-trip, and the format string is still translated when another dialect is written.
- The output of other dialects for these functions must not change; the NLS argument has no equivalent there and need not be written.
