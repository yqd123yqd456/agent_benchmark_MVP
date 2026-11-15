Optimizer: `eliminate_joins` removes a LEFT JOIN against a `DISTINCT ON` subquery although the join can multiply rows

Join elimination treats any subquery that has a `DISTINCT` node as producing unique output rows. For `SELECT DISTINCT ON (b.v) b.k FROM b` this is wrong: rows are deduplicated by `b.v`, so the projected column `b.k` is not unique, and a LEFT JOIN on `b.k` can return several rows per left row.

```python
import sqlglot
from sqlglot.optimizer import optimize

sql = ("SELECT a.k FROM a LEFT JOIN "
       "(SELECT DISTINCT ON (b.v) b.k FROM b) AS sub ON a.k = sub.k")
print(optimize(sqlglot.parse_one(sql, read="duckdb"),
               schema={"a": {"k": "INT"}, "b": {"k": "INT", "v": "INT"}},
               dialect="duckdb").sql("duckdb"))
# currently: SELECT "a"."k" AS "k" FROM "a" AS "a"      (the join is gone)
```

With `a = {(10)}` and `b = {(10,1),(10,2),(10,3)}` the original query returns 3 rows and the optimized one returns 1.

Expected behaviour: `DISTINCT ON (...)` alone must not be taken as proof that the projected columns are unique, so the join above is kept. Join elimination must still happen when uniqueness is guaranteed in another way, also when `DISTINCT ON` is present: plain `DISTINCT`, a `GROUP BY` whose keys are the projected columns, or `LIMIT 1`.
