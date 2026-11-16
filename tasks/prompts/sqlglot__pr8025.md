Optimizer: projection pruning leaves positional GROUP BY references pointing at the wrong projection

`sqlglot.optimizer.pushdown_projections.pushdown_projections` removes unused projections of subqueries and CTEs but does not look at positional references in `GROUP BY` (`GROUP BY 2`). After pruning, such a number can point at a different projection than before, or at no projection at all. (Qualification replaces most ordinals by the expression they refer to, but an ordinal that refers to a constant projection, such as `0 AS c`, stays a number, so qualified queries reach this rule with ordinals in them.)

```python
from sqlglot import parse_one
from sqlglot.optimizer.pushdown_projections import pushdown_projections

sql = "WITH x AS (SELECT t.z AS z, 0 AS c, SUM(t.d) AS s FROM t AS t GROUP BY t.z, 2) SELECT x.c AS c, x.s AS s FROM x AS x"
pushdown_projections(parse_one(sql)).sql()
# actual:   WITH x AS (SELECT 0 AS c, SUM(t.d) AS s FROM t AS t GROUP BY t.z, 2) SELECT ...   -- 2 now means SUM(t.d)
# expected: WITH x AS (SELECT 0 AS c, SUM(t.d) AS s FROM t AS t GROUP BY t.z, 1) SELECT x.c AS c, x.s AS s FROM x AS x
```

Expected behaviour

- A `GROUP BY` item that is a bare integer literal `N` with `1 <= N <=` number of projections refers to the `N`-th projection of that `SELECT` as it is before pruning.
- A projection referenced in this way is never pruned, even if nothing else uses it: `WITH x AS (SELECT 0 AS c, SUM(t.d) AS s FROM t AS t GROUP BY 1) SELECT x.s AS s FROM x AS x` is returned unchanged (today `0 AS c` is removed and `GROUP BY 1` then refers to the aggregate).
- After pruning, every such ordinal is rewritten to the new 1-based position of the projection it referred to. Several ordinals, repeated ordinals and ordinals in any order are all handled this way; the number of `GROUP BY` items and their order do not change, and no grouping key is dropped. For example `SELECT y.a AS a FROM (SELECT t.a AS a, t.b AS b, 'k' AS c, 1 AS e, COUNT(*) AS n FROM t AS t GROUP BY t.a, 4, 3, 4) AS y` becomes `SELECT y.a AS a FROM (SELECT t.a AS a, 'k' AS c, 1 AS e FROM t AS t GROUP BY t.a, 3, 2, 3) AS y`.
- `GROUP BY` items that are not bare integer literals (columns, expressions) are left as they are and do not keep projections alive; a projection that is neither used by the outer query nor referenced by an ordinal is still pruned (`t.z AS z` and `t.b AS b` in the examples above).
- The rule's optional `journal` argument keeps its contract: every in-place change made by the rule, including rewritten ordinals, is recorded, so that `sqlglot.optimizer.journal.revert(journal)` restores an expression equal to the one passed in.
