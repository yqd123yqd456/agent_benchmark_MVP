Executor: `SELECT DISTINCT ... ORDER BY ...` does not return rows in the requested order

The Python executor (`sqlglot.executor.execute`) returns the rows of a `SELECT DISTINCT` query with an `ORDER BY` in the wrong order: de-duplication does not preserve the sort.

```python
from sqlglot.executor import execute

tables = {"x": [{"a": 1, "b": 5}, {"a": 3, "b": 6}, {"a": 2, "b": 7}, {"a": 3, "b": 6}]}
schema = {"x": {"a": "int", "b": "int"}}
execute("SELECT DISTINCT a FROM x ORDER BY a DESC", schema, tables=tables).rows
# expected: [(3,), (2,), (1,)]
```

Expected behaviour

The result of a `SELECT DISTINCT` query contains each distinct output row once, in the order given by `ORDER BY`, and `LIMIT` / `OFFSET` are applied to that ordered, de-duplicated result (`SELECT DISTINCT a FROM x ORDER BY a DESC LIMIT 1` returns `[(3,)]` for the table above, and adding `OFFSET 1` returns `[(2,)]`). This must hold for every form of sort key:

- a selected column, ascending or descending, including `NULLS FIRST` / `NULLS LAST` (NULL is one distinct value);
- several selected columns, e.g. `SELECT DISTINCT a, b FROM x ORDER BY b DESC`;
- the alias of a computed projection (`SELECT DISTINCT a + 1 AS c FROM x ORDER BY c DESC`), or the projection's expression written out again, whether the projection is aliased or not (`SELECT DISTINCT a AS z FROM x ORDER BY x.a DESC`, `SELECT DISTINCT a + 1 AS z FROM x ORDER BY a + 1 DESC`, `SELECT DISTINCT UPPER(c) FROM x ORDER BY UPPER(c) DESC`);
- an expression over selected columns that is not itself selected (`SELECT DISTINCT a FROM x ORDER BY a + 1 DESC`);
- with `GROUP BY`: a grouped column, or an aggregate that is not selected (`SELECT DISTINCT a FROM x GROUP BY a ORDER BY AVG(b)`); selected aggregates keep working (`SELECT DISTINCT a, SUM(b) AS s FROM x GROUP BY a ORDER BY a DESC`);
- a column that is not in the select list, including a column of another joined table (`SELECT DISTINCT x.a FROM x JOIN y ON x.id = y.id ORDER BY y.a`). Postgres rejects this; the executor follows DuckDB/SQLite and accepts it. When several input rows collapse into one distinct output row, the sort key of that output row is the key of the first of those input rows in input order. With `x = [{"a": 5, "b": 10}, {"a": 1, "b": 10}, {"a": 3, "b": 20}]`, `SELECT DISTINCT b FROM x ORDER BY a` returns `[(20,), (10,)]` and `... ORDER BY a DESC` returns `[(10,), (20,)]`.

Queries without `DISTINCT`, and `DISTINCT` queries without `ORDER BY`, must return the same rows as before.
