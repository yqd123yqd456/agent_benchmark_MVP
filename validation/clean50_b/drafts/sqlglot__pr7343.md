Scope analysis: correlated subquery not detected when the outer table has the same name as a CTE

The scope API (`sqlglot.optimizer.scope`) reports a correlated subquery as non-correlated when the outer table it refers to is a CTE that is selected under its own name (without an alias). The outer reference is then missing from `Scope.external_columns` and `Scope.is_correlated_subquery` is `False`.

```python
from sqlglot import parse_one
from sqlglot.optimizer.scope import traverse_scope

sql = """
WITH orders AS (SELECT 1 AS id, 2 AS amount)
SELECT orders.id FROM orders
WHERE orders.amount > (SELECT AVG(o.amount) FROM orders AS o WHERE o.id <> orders.id)
"""
sub = next(s for s in traverse_scope(parse_one(sql)) if s.is_subquery)
sub.is_correlated_subquery                  # now False, expected True
[c.sql() for c in sub.external_columns]     # now [],    expected ['orders.id']
```

Inside the subquery the CTE is only selected as `o`, so `orders.id` can only refer to the `orders` of the outer query. If the outer query selects the CTE under a different alias (`FROM orders AS a` and `a.id` in the subquery) the result is already correct. This used to work in older releases.

Expected behaviour

- A qualified column of a scope is external when its table qualifier is not the name (alias) of a source that this scope itself selects from in its `FROM`/`JOIN` clauses. A CTE name that is merely visible in the scope, but that the scope does not select from under that name, does not make the column local.
- Such columns are listed in `Scope.external_columns` (one entry per occurrence, as usual), and a subquery scope that has external columns reports `is_correlated_subquery == True`.
- Columns whose qualifier is a source the scope does select from stay local: in `WITH x AS (SELECT 1 AS id) SELECT x.id, (SELECT MAX(x.id) FROM x) AS mx FROM x` the subquery is not correlated and has no external columns.
- Everything else about external column detection is unchanged (for example subqueries without outer references, or outer tables that do not collide with a CTE name).
