Qualify: struct field access is misread when a source alias has the same name as the struct column

`sqlglot.optimizer.qualify.qualify` normally turns a struct field reference such as `p.home.city` (`p` is a table alias, `home` a struct column of `p`, `city` a field of the struct) into a field access on the column `p.home`. This does not happen when another source of the query happens to be aliased `home`: the reference is then kept as a plain column `city` of table `home` in database `p`, which is wrong.

```python
from sqlglot import exp, parse_one
from sqlglot.optimizer.qualify import qualify

schema = {
    "person": {"id": "INT", "home": "STRUCT<city TEXT, geo STRUCT<city TEXT>>"},
    "homes": {"id": "INT", "city": "TEXT"},
}
q = qualify(
    parse_one("SELECT p.home.city FROM person AS p JOIN homes AS home ON p.id = home.id"),
    schema=schema,
    identify=False,
)
q.find(exp.Dot) == exp.Dot.build([exp.column("home", table="p"), exp.to_identifier("city")])
# actual: False (there is no exp.Dot at all)      expected: True
```

Expected behaviour

- A dotted reference `a.b.c[.d ...]` whose first part `a` names a source of the query, and whose second part `b` is a column of that source according to the schema, is a struct field access on column `a.b`. It must be qualified exactly like the same reference in a query without the colliding alias (compare `SELECT p.home.city FROM person AS p`, which already gives the tree above): an `exp.Dot` chain whose innermost operand is the column `b` of table `a` and whose remaining parts are identifiers.
- This holds regardless of which later part collides with a source alias. With a source aliased `geo`, `SELECT p.home.geo.city FROM person AS p CROSS JOIN homes AS geo` yields `exp.Dot.build([exp.column("home", table="p"), exp.to_identifier("geo"), exp.to_identifier("city")])`.
- The source `a` may also come from an enclosing query (correlated subquery): in `SELECT (SELECT p.home.city FROM homes AS home WHERE home.id = p.id) FROM person AS p` the reference is the same field access on `p.home`.
- References that really are database-qualified columns keep their current treatment. If the first part names a source that has no column called like the second part, nothing changes: in `SELECT db.home.city FROM db.home AS home JOIN db.other AS db ON home.id = db.id` (schema `{"db": {"home": {"id": "INT", "city": "TEXT"}, "other": {"id": "INT"}}}`) the reference stays the column `city` of table `home`.
