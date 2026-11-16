Presto/Trino: `EXPLODE` of a map is rewritten as if the argument were an array

In Spark, `EXPLODE(map)` returns one row per map entry with two columns, the key and the value (default names `key` and `value`; `EXPLODE(m) AS (k, v)` names them). Presto and Trino express this with `UNNEST(map) AS t(k, v)`.

When SQLGlot generates Presto/Trino SQL it rewrites every `EXPLODE` projection with the array recipe (a position series, `UNNEST(...) WITH ORDINALITY`, `IF(pos = ...)`). For a map argument this is wrong: the key column is lost or treated as an ordinal position. For example

```python
from sqlglot import parse_one
from sqlglot.optimizer.annotate_types import annotate_types

annotate_types(parse_one("SELECT EXPLODE(MAP(1, 'a')) AS (k, v)", read="spark")).sql("presto")
```

currently returns `SELECT IF(_u.pos = _u_2.k, _u_2.v) AS v FROM UNNEST(SEQUENCE(1, GREATEST(CARDINALITY(MAP(ARRAY[1], ARRAY['a']))))) AS _u(pos) CROSS JOIN UNNEST(MAP(ARRAY[1], ARRAY['a'])) WITH ORDINALITY AS _u_2(v, k) WHERE ...`.

Expected behaviour (write dialects `presto` and `trino`)

The map rewrite applies to a projection when all of these hold:

- the projection is an `EXPLODE(...)` call (not `POSEXPLODE` or another variant) that is either the whole projection or has a two-name alias list, `EXPLODE(m) AS (k, v)`;
- the type of the argument is known to be a map, that is, the expression was type-annotated before generation (`annotate_types`, with a schema where columns are involved) and the argument's type is `MAP`.

Then:

- the projection is replaced by two projections at the same position, `<src>.<key> AS <key>, <src>.<value> AS <value>`;
- `<key>` and `<value>` are the two names of the alias list if there is one (their quoting is preserved); otherwise `key` and `value`, made unique against the other projection names of the query in the usual SQLGlot way (`key_2`, ...);
- the map is unnested directly, without `WITH ORDINALITY`: `UNNEST(<map>) AS <src>(<key>, <value>)`. It becomes the `FROM` source if the query has none, and is appended as a `CROSS JOIN` otherwise;
- no position series source, no `IF(...)` and no `WHERE` condition are produced for such a projection;
- `<src>` is named exactly like the per-explode `UNNEST` source of the existing array rewrite: the name `_u` (or the first free `_u_N` if a source of that name exists) stays reserved for the position series even when the series is not emitted, and each exploded projection takes the next free name. With no conflicting source names the first map explode is therefore `_u_2`, a second one `_u_3`.

Examples

- the Presto statement above -> `SELECT _u_2.k AS k, _u_2.v AS v FROM UNNEST(MAP(ARRAY[1], ARRAY['a'])) AS _u_2(k, v)`
- with `schema = {"tbl": {"cells": "MAP<INT, STRING>"}}`, `annotate_types(parse_one("SELECT EXPLODE(tbl.cells) FROM tbl", read="spark"), dialect="spark", schema=schema).sql("trino")` -> `SELECT _u_2.key AS key, _u_2.value AS value FROM tbl CROSS JOIN UNNEST(tbl.cells) AS _u_2(key, value)`
- after `sqlglot.optimizer.qualify.qualify(parse_one("SELECT EXPLODE(cells) AS (cell_id, cell_name) FROM tbl", read="spark"), dialect="spark", schema=schema)` followed by `annotate_types(..., dialect="spark", schema=schema)`, `.sql("trino")` -> `SELECT _u_2."cell_id" AS "cell_id", _u_2."cell_name" AS "cell_name" FROM "tbl" AS "tbl" CROSS JOIN UNNEST("tbl"."cells") AS _u_2("cell_id", "cell_name")`

Must be kept

- Without type information the output is unchanged (`parse_one("SELECT EXPLODE(tbl.cells) FROM tbl", read="spark").sql("trino")` still uses the array recipe).
- `EXPLODE` of an array, `POSEXPLODE`, and an explode with a single alias (`EXPLODE(x) AS a`) are generated as before.
- Other target dialects are not changed by this task. The public helper `sqlglot.transforms.explode_projection_to_unnest(index_offset)` keeps its current behaviour when it is called as today.

Interface contract

The tests check only the generated SQL strings (`_u_2`, `key`, `value` as shown above).
