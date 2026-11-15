Optimizer `simplify`: range comparisons against string literals are compared as strings, even for numeric columns

`simplify` merges or drops range comparisons against string literals by comparing the literals as strings. When the column is not a string, the engine compares numerically, so the simplified query returns different rows.

```python
from sqlglot.optimizer import optimize

schema = {"x": {"a": "INT"}}
print(optimize("SELECT x.a FROM x WHERE x.a > '9' AND x.a > '10'", schema=schema, dialect="duckdb").sql("duckdb"))
# currently: SELECT "x"."a" AS "a" FROM "x" AS "x" WHERE "x"."a" > '9'
```

With `x(a) = 9, 10, 11` (INT) the original query returns `[11]` and the optimized one `[10, 11]`, because `'9' > '10'` as strings. Likewise `x.a = '10' AND x.a < '9'` is simplified to `x.a = '10'` although the original returns no rows.

Expected behaviour: string literals in such range comparisons (`>`, `<`, `=`, combined with `AND` or `OR`) are only compared with each other when the compared expression is known to be a text type. If its type is numeric or unknown (including when no type information is available), the predicates are left unchanged. For a `TEXT` column the existing simplification stays, e.g. `x.a > '10' AND x.a > '9'` still becomes `x.a > '9'`.
