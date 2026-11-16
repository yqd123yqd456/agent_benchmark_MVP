Optimizer: `canonicalize` crashes on `DATEDIFF` when argument types are unknown

`sqlglot.optimizer.canonicalize.canonicalize` raises `AttributeError: 'NoneType' object has no attribute 'this'` for a query containing a date difference whose arguments carry no type information, for example when it is called on an expression that has not been through `annotate_types`.

```python
from sqlglot import parse_one
from sqlglot.optimizer.canonicalize import canonicalize

canonicalize(parse_one("SELECT DATEDIFF(start_ts, end_ts) AS d FROM events")).sql()
# now:      AttributeError
# expected: 'SELECT DATEDIFF(CAST(start_ts AS DATETIME), CAST(end_ts AS DATETIME)) AS d FROM events'
```

Expected behaviour

- `canonicalize` must not fail when an argument of a date difference has no type.
- `canonicalize` already wraps every date-difference argument that is not known to be of a temporal type in `CAST(... AS DATETIME)`. An argument without any type information is "not known to be temporal" and is handled the same way, so it is cast to `DATETIME`. This applies to each argument independently and wherever the function appears in the query (projection, `WHERE`, ...).
- Behaviour for typed expressions is unchanged: arguments with a temporal type are left alone and typed non-temporal arguments are cast. For example, after `annotate_types` with the schema `{"t": {"a": "TIMESTAMP"}}`, `SELECT DATEDIFF(t.a, '2020-01-01') FROM t` still becomes `SELECT DATEDIFF(t.a, CAST('2020-01-01' AS DATETIME)) FROM t`.
