Type annotation: ORDER BY references to projection aliases are left untyped

After qualification, an `ORDER BY` term that refers to an output column of the query by its alias stays an unqualified column (this is valid SQL and intended). `sqlglot.optimizer.annotate_types.annotate_types` does not resolve such a reference, so its type is `UNKNOWN`, and so is the type of any `ORDER BY` expression built on it.

```python
from sqlglot import parse_one, exp
from sqlglot.optimizer.qualify import qualify
from sqlglot.optimizer.annotate_types import annotate_types

schema = {"t": {"x": "INT", "z": "TEXT", "category": "TEXT"}, "u": {"a": "INT", "x": "INT"}}

def order_types(sql):
    query = annotate_types(qualify(parse_one(sql), schema=schema), schema=schema)
    return [o.this.type.sql() for o in query.find(exp.Order).expressions]

order_types("SELECT x + 1 AS y FROM t ORDER BY y")
# actual: ['UNKNOWN']   expected: ['INT']
```

Expected behaviour

- In `ORDER BY`, an unqualified column whose name is the alias of a projection of the same query gets the type of that projection. This includes projections that are plain columns (after qualification `SELECT x, z FROM t ORDER BY x` sorts by the output column `x`), aggregates, window functions, `CASE`, `CAST` and scalar subqueries, and it is independent of sort modifiers (`ASC`/`DESC`, `NULLS FIRST`/`NULLS LAST`) and of the number of sort terms: `SELECT category, COUNT(*) AS cnt FROM t GROUP BY category ORDER BY cnt DESC NULLS LAST` gives `['BIGINT']`.
- The alias decides, not a source column, table or CTE that happens to have the same name: `SELECT t.z AS x FROM t, u ORDER BY x` gives `['TEXT']`. If several projections have the same alias, the last one is used (`SELECT x AS y, z AS y FROM t ORDER BY y` gives `['TEXT']`).
- Expressions in `ORDER BY` that contain such references are typed from them with the normal annotation rules, at any nesting depth (arithmetic, parentheses, function calls): `SELECT x AS a, z AS b FROM t ORDER BY CONCAT(b, CAST(a AS TEXT)), a + 1` gives `['VARCHAR', 'INT']`.
- The same applies to the `ORDER BY` of a set operation (`UNION [ALL]`, `INTERSECT`, `EXCEPT`), whose output columns are named and typed by its first query: `SELECT x AS y FROM t UNION ALL SELECT a FROM u ORDER BY y` gives `['INT']`; and to an `ORDER BY` inside a subquery or derived table.
- A subquery inside `ORDER BY` is a scope of its own: its columns keep the types they resolve to there (in `SELECT x AS a FROM t ORDER BY (SELECT MAX(a) FROM u)` the inner `a` is `u.a`), and the surrounding term is typed from the subquery's result as usual.
- Everything that is typed today stays as it is: sort terms that are qualified columns not in the projection list (`SELECT x FROM t ORDER BY z` gives `['TEXT']`), projections, and all other clauses. Annotating queries such as `SELECT (SELECT col) FROM t` or `SELECT _col AS _col FROM t` (with `col` / `_col` being columns of `t`) must still terminate without error.
