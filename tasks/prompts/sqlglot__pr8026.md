Optimizer: add a journal that records the mutations of optimizer rules so they can be reverted

Some optimizer rules modify the syntax tree in place by detaching nodes: `eliminate_ctes` removes unused CTEs and `pushdown_projections` removes unused projections. There is currently no way to undo such a rule on the same tree. Add a small journal facility and let these two rules write to it.

Interface contract (checked by the tests)

New module `sqlglot.optimizer.journal` with two functions:

- `record(journal, node, arg_key)`: appends to the list `journal` what is needed to restore the current value of `node.args[arg_key]`. It is called before the argument is mutated. If the value is a list, later changes to that list (or replacing it) must not affect what was recorded.
- `revert(journal)`: restores every recorded argument, most recent first, and leaves `journal` empty (`journal == []`). Restored child expressions are reattached correctly: for each restored child, `child.parent` is the node, `child.arg_key` is the argument name and `child.index` is its position in the list.

A journal is a plain Python `list`; callers create it with `[]` and may reuse the same list for several rule invocations.

Both rules accept an optional keyword argument `journal` (default `None`, meaning the behaviour is unchanged):

- `sqlglot.optimizer.eliminate_ctes.eliminate_ctes(expression, journal=journal)`
- `sqlglot.optimizer.pushdown_projections.pushdown_projections(expression, schema=schema, journal=journal)`

When a journal is passed, the rule records its mutations so that `revert(journal)` afterwards restores the tree to exactly the SQL it had before the rule ran.

Expected behaviour

```python
from sqlglot import parse_one, optimizer
from sqlglot.optimizer.journal import record, revert

journal = []
expression = parse_one("SELECT a, b FROM x")
record(journal, expression, "expressions")
expression.set("expressions", [expression.expressions[0]])
expression.sql()          # 'SELECT a FROM x'
revert(journal)
expression.sql()          # 'SELECT a, b FROM x'
journal                   # []
```

`eliminate_ctes` with a journal, followed by `revert`, must restore the original statement in each of these situations:

- the only CTE is removed, which removes the whole `WITH` clause: `WITH y AS (SELECT a FROM x) SELECT a FROM z` becomes `SELECT a FROM z`, and is restored by `revert`;
- one of several CTEs is removed and the `WITH` clause stays;
- a chain of CTEs is removed one after another (`WITH y AS (SELECT a FROM x), z AS (SELECT a FROM y) SELECT 1 AS c` becomes `SELECT 1 AS c`), so the same `WITH` clause is recorded more than once.

`pushdown_projections` with a journal: for a qualified query such as `SELECT t.a AS a FROM (SELECT x.a AS a, x.b AS b FROM x AS x) AS t` the rule removes the unused projection `b` from the subquery; `revert` restores it.

The results of both rules without a journal must not change.
