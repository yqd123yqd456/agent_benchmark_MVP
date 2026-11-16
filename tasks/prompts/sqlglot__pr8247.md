Optimizer: a table-qualified exclusion in `SELECT * EXCEPT (...)` removes the column from every source

When an unqualified star with an exclusion list is expanded during qualification (`sqlglot.optimizer.qualify.qualify`), an entry that is qualified with a source name, such as `source_b.visit_id`, is reduced to its bare column name and applied to all sources of the star. A column with the same name in another source disappears from the result, and a later reference to it fails.

```python
from sqlglot import parse_one
from sqlglot.optimizer.qualify import qualify

sql = """
WITH source_a AS (SELECT 1 AS left_id, 'keep' AS visit_id),
     source_b AS (SELECT 1 AS right_id, 'drop' AS visit_id),
     joined AS (
       SELECT * EXCEPT (source_b.visit_id)
       FROM source_a JOIN source_b ON source_a.left_id = source_b.right_id
     )
SELECT joined.visit_id FROM joined
"""
qualify(parse_one(sql, read="databricks"), dialect="databricks")
# actual:   sqlglot.errors.OptimizeError: Unknown column: visit_id
# expected: no error; `joined` projects source_a.left_id, source_a.visit_id and source_b.right_id
```

Expected behaviour

- In the exclusion list of a star (`EXCEPT (...)` and the equivalent spellings of other dialects), an entry qualified with a source name or alias excludes that column only from that source. Columns with the same name coming from other sources stay in the expansion, in their usual position.
- An unqualified entry keeps its current meaning: the column is excluded from every source the star expands to.
- Qualified and unqualified entries can be mixed in one list, and several qualified entries can name different sources. With the schema `o(id, k, note)` and `p(k, note, price)`:

```python
schema = {"o": {"id": "INT", "k": "INT", "note": "TEXT"}, "p": {"k": "INT", "note": "TEXT", "price": "INT"}}

def q(sql):
    return qualify(parse_one(sql), schema=schema, quote_identifiers=False).sql()

q("SELECT * EXCEPT (p.note) FROM o JOIN p ON o.k = p.k")
# SELECT o.id AS id, o.k AS k, o.note AS note, p.k AS k, p.price AS price FROM o AS o JOIN p AS p ON o.k = p.k
q("SELECT * EXCEPT (id, p.k, o.note) FROM o JOIN p ON o.k = p.k")
# SELECT o.k AS k, p.note AS note, p.price AS price FROM o AS o JOIN p AS p ON o.k = p.k
```

- Everything else about star expansion is unchanged, e.g. `q("SELECT * EXCEPT (note) FROM o JOIN p ON o.k = p.k")` still gives `SELECT o.id AS id, o.k AS k, p.k AS k, p.price AS price FROM o AS o JOIN p AS p ON o.k = p.k`, and exclusions on a qualified star (`p.* EXCEPT (note)`) behave as before.
