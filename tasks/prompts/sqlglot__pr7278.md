qualify: schema-qualified column resolves to the wrong alias when the same table is joined twice

When a query uses the same schema-qualified table twice, once without an alias and once with an explicit alias, `sqlglot.optimizer.qualify.qualify` attaches column references that are written with the full table name to the explicitly aliased occurrence instead of the unaliased one.

```python
from sqlglot import parse_one
from sqlglot.optimizer.qualify import qualify

sql = "SELECT s.orders.id FROM s.orders LEFT JOIN s.orders AS prev ON prev.id = s.orders.parent_id"
qualify(parse_one(sql)).sql()
# now:      SELECT "prev"."id" AS "id" FROM "s"."orders" AS "orders" LEFT JOIN "s"."orders" AS "prev" ON "prev"."id" = "prev"."parent_id"
# expected: SELECT "orders"."id" AS "id" FROM "s"."orders" AS "orders" LEFT JOIN "s"."orders" AS "prev" ON "prev"."id" = "orders"."parent_id"
```

The query changes meaning: the join condition now compares `prev` with itself.

Expected behaviour

- A column written with the full table name (`s.orders.id`, or with a catalog, `c.s.orders.id`) refers to the occurrence of that table that has no explicit alias. That occurrence gets the table name as its alias (`"s"."orders" AS "orders"`), and such columns are rewritten to use it (`"orders"."id"`). Columns written with the explicit alias (`prev.id`) keep referring to the aliased occurrence.
- This holds everywhere such a column can appear (projection, `ON`, `WHERE`), for any join type, and regardless of which of the two occurrences comes first in the query.
- It needs no schema and no particular dialect.
- Queries in which a table occurs only once, or only with the name written the short way (`orders.id`), are qualified as before.
