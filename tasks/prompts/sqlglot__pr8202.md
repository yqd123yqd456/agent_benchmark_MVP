Optimizer: `qualify` does not resolve Snowflake positional column references (`t.$1`)

In Snowflake, `<source>.$N` refers to the N-th column (1-based) of the table, CTE or subquery `<source>`. `sqlglot.optimizer.qualify.qualify` treats `$N` as an opaque name, so the reference is never replaced by the real column and later optimizer steps cannot see which column is used.

All examples below are the result of

```python
from sqlglot import parse_one
from sqlglot.optimizer.qualify import qualify

qualify(parse_one(sql, dialect="snowflake"), dialect="snowflake", schema=schema, quote_identifiers=False).sql("snowflake")
```

with `schema = {"x": {"a": "INT", "b": "INT"}}` unless stated otherwise.

Expected behaviour (Snowflake dialect only)

1. Resolution. When the complete column list of the source is known, `t.$N` is replaced by a normal reference to the N-th column, anywhere in the query (also inside larger expressions). The projection alias is then derived from the resolved column as usual.

   - `WITH t AS (SELECT PARSE_JSON('{"id": 1}') AS data, 'file' AS filepath) SELECT t.$1:"id"::INT AS id, t.$2 AS filename FROM t` -> `WITH T AS (SELECT PARSE_JSON('{"id": 1}') AS DATA, 'file' AS FILEPATH) SELECT CAST(GET_PATH(T.DATA, 'id') AS INT) AS ID, T.FILEPATH AS FILENAME FROM T AS T`
   - For a table with an alias column list the aliases replace the first schema columns: `SELECT x.$1, x.$2 FROM x AS x(alias_name)` -> `SELECT X.ALIAS_NAME AS ALIAS_NAME, X.B AS B FROM X AS X(ALIAS_NAME)`
   - For a table of a schema with visibility information only the visible columns are counted.

2. Quoting. The resolved identifier keeps the quoting of the column it refers to. A column of a CTE or subquery that was written with quotes stays quoted, whether or not the quotes are needed; a column that comes from the schema is quoted only if it has to be.

   - `WITH t AS (SELECT 1 AS "SELECT") SELECT t.$1 FROM t` -> `WITH T AS (SELECT 1 AS "SELECT") SELECT T."SELECT" AS "SELECT" FROM T AS T`
   - `WITH t("lower") AS (SELECT 1) SELECT t.$1 FROM t` -> `WITH T AS (SELECT 1 AS "lower") SELECT T."lower" AS "lower" FROM T AS T` (the quoting of a CTE column alias must survive the existing push-down of CTE column aliases)
   - with `MappingSchema({"t": {"hidden": "INT", "HAS SPACE": "INT"}}, visible={"T": {"HAS SPACE"}}, dialect="snowflake")`: `SELECT t.$1 FROM t` -> `SELECT T."HAS SPACE" AS "HAS SPACE" FROM T AS T`

3. References that are left positional. In the following cases the `$N` reference is kept as it is, no error is raised (also when `allow_partial_qualification` is not set), and an unaliased projection gets the usual generated alias (`_COL_0`, ...):

   - the N-th column name occurs more than once in the source: `WITH t AS (SELECT 1 AS x, 2 AS x, 3 AS y) SELECT t.$2, t.$3 FROM t` -> `WITH T AS (SELECT 1 AS X, 2 AS X, 3 AS Y) SELECT T.$2 AS _COL_0, T.Y AS Y FROM T AS T`;
   - the columns of the source are unknown or not completely known: a table that is not in the schema (`SELECT t.$1 FROM source AS t` -> `SELECT T.$1 AS _COL_0 FROM SOURCE AS T`), a CTE or subquery that selects `*` from such a table (`WITH t AS (SELECT * FROM source) SELECT t.$1 FROM t` -> `WITH T AS (SELECT * FROM SOURCE AS SOURCE) SELECT T.$1 AS _COL_0 FROM T AS T`), and a position beyond the alias column list of a table that is not in the schema (`SELECT x.$2 FROM unknown AS x(alias_name)` -> `SELECT X.$2 AS _COL_0 FROM UNKNOWN AS X(ALIAS_NAME)`);
   - the source has a `PIVOT` or `UNPIVOT` operator, or the reference names the alias of a `PIVOT`/`UNPIVOT`. The position is kept, but the table qualifier must name the alias under which the output of the (last) pivot operator of that source is visible after qualification:
     - `WITH t AS (SELECT 1 AS id, 2 AS v, 'a' AS k) SELECT t.$2 FROM t PIVOT(SUM(v) FOR k IN ('a' AS a))` -> `WITH T AS (SELECT 1 AS ID, 2 AS V, 'a' AS K) SELECT _0.$2 AS _COL_0 FROM T AS T PIVOT(SUM(T.V) FOR T.K IN ('a' AS A)) AS _0`
     - `WITH t AS (SELECT 1 AS id, 2 AS v, 'a' AS k) SELECT p.$2 FROM t PIVOT(SUM(v) FOR k IN ('a' AS "SELECT")) AS p` -> `WITH T AS (SELECT 1 AS ID, 2 AS V, 'a' AS K) SELECT P.$2 AS _COL_0 FROM T AS T PIVOT(SUM(T.V) FOR T.K IN ('a' AS "SELECT")) AS P`
     - `WITH t AS (SELECT 1 AS "SELECT", 2 AS a, 3 AS b) SELECT t.$1 FROM t UNPIVOT(v FOR k IN (a, b))` -> `WITH T AS (SELECT 1 AS "SELECT", 2 AS A, 3 AS B) SELECT T.$1 AS _COL_0 FROM T AS T UNPIVOT(V FOR K IN (A, B)) AS T`; the same holds for a chain `t PIVOT(...) UNPIVOT(...)`, whose last operator ends up with the alias `T`.

   A pivot on another source of the same query does not prevent resolution: in `WITH t AS (SELECT 1 AS x), s AS (SELECT 1 AS id, 2 AS v, 'a' AS k) SELECT t.$1, p.$2 FROM t CROSS JOIN s PIVOT(SUM(v) FOR k IN ('a' AS a)) AS p`, `t.$1` becomes `T.X AS X` and `p.$2` stays `P.$2 AS _COL_1`.

4. Out of range. If the column list is completely known and N is larger than the number of columns (or smaller than 1), `qualify` raises `sqlglot.errors.OptimizeError` with the message `Positional reference $2 is out of range for source 'T'` (position and normalized source name substituted). With `allow_partial_qualification=True` no error is raised and the reference is left positional: `WITH t AS (SELECT 1 AS a) SELECT t.$2 FROM t` -> `WITH T AS (SELECT 1 AS A) SELECT T.$2 AS _COL_0 FROM T AS T`.

5. Other dialects. `$N` is not a positional reference in other dialects; their behaviour must not change. With `dialect="postgres"` and `allow_partial_qualification=True`, `WITH t AS (SELECT 1 AS a) SELECT t.$1 FROM t` still gives `WITH t AS (SELECT 1 AS a) SELECT t.$1 AS _col_0 FROM t AS t`.

Interface contract (checked by the tests)

- Error type and text of rule 4: `OptimizeError`, `Positional reference $<N> is out of range for source '<source>'`.
