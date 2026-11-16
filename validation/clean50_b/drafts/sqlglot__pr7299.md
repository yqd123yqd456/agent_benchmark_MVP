Optimizer: predicate pushdown puts an OR-of-ANDs filter into joins that cannot see all of its tables, and join optimization then fails with "Cycle error"

When a `WHERE` clause is a disjunction of conjunctions (DNF) whose blocks all reference the same joined tables, `sqlglot.optimizer.pushdown_predicates.pushdown_predicates` adds the whole predicate to the `ON` clause of every one of those joins, including a join that comes before another table the predicate references. The earlier join's condition then depends on a table that is joined later; `sqlglot.optimizer.optimize_joins.optimize_joins` sees a circular dependency between the joins and raises `ValueError: Cycle error`.

```python
from sqlglot import parse_one
from sqlglot.optimizer.pushdown_predicates import pushdown_predicates
from sqlglot.optimizer.optimize_joins import optimize_joins

sql = """
SELECT o.id FROM orders AS o
JOIN items AS i ON i.order_id = o.id
JOIN products AS p ON p.id = i.product_id
WHERE (i.qty > 10 AND p.kind = 'a') OR (i.qty > 100 AND p.kind = 'b')
"""
pushdown_predicates(parse_one(sql)).sql()
# actual: the predicate is added to both joins
#   ... JOIN items AS i ON ((i.qty > 10 AND p.kind = 'a') OR (i.qty > 100 AND p.kind = 'b')) AND i.order_id = o.id JOIN products AS p ON (...) AND i.product_id = p.id WHERE ...
# and optimize_joins(...) of that result raises ValueError: Cycle error
# expected:
#   SELECT o.id FROM orders AS o JOIN items AS i ON i.order_id = o.id JOIN products AS p ON ((i.qty > 10 AND p.kind = 'a') OR (i.qty > 100 AND p.kind = 'b')) AND i.product_id = p.id WHERE (i.qty > 10 AND p.kind = 'a') OR (i.qty > 100 AND p.kind = 'b')
```

Expected behaviour

- A predicate in this form is added to a join's `ON` clause only if every table it references is the joined table itself or appears earlier in the `FROM` / `JOIN` list. A join that precedes one of the referenced tables is left untouched. In the example only the `products` join receives the predicate; with four tables `a, b, c, d` joined in that order and a predicate over `b` and `d`, only the join of `d` receives it. This is the rule that already applies to conjunctive predicates.
- The result of `pushdown_predicates` for such queries can be passed to `optimize_joins` without an error.
- Everything else about the rule stays as it is: the `WHERE` clause is kept, the predicate is placed in front of the existing join condition exactly as today, and a predicate whose referenced tables are all visible at the join is still pushed. For example `SELECT a.id FROM t_a AS a JOIN t_b AS b ON b.a_id = a.id JOIN t_c AS c ON c.b_id = b.id WHERE (b.x = 1 AND b.y = 1) OR (b.x = 2 AND b.y = 0)` still gives `... JOIN t_b AS b ON ((b.x = 1 AND b.y = 1) OR (b.x = 2 AND b.y = 0)) AND a.id = b.a_id JOIN t_c AS c ON b.id = c.b_id WHERE ...`.
