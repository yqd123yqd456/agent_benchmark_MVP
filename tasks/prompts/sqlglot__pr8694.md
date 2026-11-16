Optimizer: type annotation of struct-valued subqueries and whole-row references

`sqlglot.optimizer.annotate_types.annotate_types` does not (or not correctly) infer the type of expressions whose value is a whole row:

- BigQuery `SELECT AS STRUCT` subqueries used as a value, `(SELECT AS STRUCT 1 AS x)` and `ARRAY(SELECT AS STRUCT 1 AS x)`;
- a reference to a table, derived table or CTE by its name where a value is expected, e.g. `SELECT r FROM (SELECT 1 AS x) AS r` (DuckDB and BigQuery allow this; the qualifier turns `r` into a row reference, `exp.TableColumn`).

In the examples, `qualify` is `sqlglot.optimizer.qualify.qualify` and `annotate_types` is `sqlglot.optimizer.annotate_types.annotate_types`. "Type of the query" means the type of its first projection, `tree.selects[0].type`.

Required behaviour

1. BigQuery, struct-valued subqueries. After `qualify(parse_one(sql, dialect="bigquery"), dialect="bigquery")`, `selects[0].type.sql("bigquery")` is:

   - `SELECT (SELECT AS STRUCT 1 AS x, 'a' AS y) AS value` -> `STRUCT<x INT64, y STRING>`
   - `SELECT ARRAY(SELECT AS STRUCT 1 AS x) AS value` -> `ARRAY<STRUCT<x INT64>>` (already the case today; must stay)
   - a plain scalar subquery keeps the type of its single projection: `SELECT (SELECT 1 AS x) AS value` -> `INT64`, `SELECT ARRAY(SELECT 1 AS x) AS value` -> `ARRAY<INT64>`.

2. Row references. A row reference to a derived table, CTE, set operation or schema table has the type `STRUCT<name1 type1, name2 type2, ...>` built from the output column names and types of that source, in order. This must work for DuckDB as well as BigQuery. With `tree = qualify(parse_one(sql, dialect="duckdb"), dialect="duckdb"); annotate_types(tree, dialect="duckdb")`:

   - `SELECT r FROM (SELECT 1 AS x, 'a' AS y) AS r` -> `STRUCT<x INT, y VARCHAR>`
   - `WITH r AS (SELECT 1 AS x) SELECT r FROM r` -> `STRUCT<x INT>`
   - set operations use the coerced column types of the set operation: `SELECT r FROM (SELECT 1 AS x UNION ALL SELECT CAST(2 AS DOUBLE) AS x) AS r` -> `STRUCT<x DOUBLE>`; `SELECT r FROM (SELECT 1 AS x UNION ALL BY NAME SELECT 'a' AS y) AS r` -> `STRUCT<x INT, y VARCHAR>`
   - a scalar subquery is not a row reference and is not turned into a struct: `SELECT (SELECT 1 AS x)` -> `INT`.

   The resulting type must compare equal to `exp.DataType.build("STRUCT<x INT, y VARCHAR>")` (default dialect), i.e. a nested `STRUCT` data type whose fields are column definitions with an unquoted identifier and a data type.

3. Incomplete information gives `UNKNOWN`, never a partial struct. If the type of any field of the row is unknown or missing, the row reference is annotated as `UNKNOWN` (`exp.DType.UNKNOWN`). For both `bigquery` and `duckdb`, with `schema = {"t": {"a": "INT", "b": KIND}}`, `tree = qualify(parse_one(sql, dialect=d), schema=schema, dialect=d); annotate_types(tree, schema=schema, dialect=d)`:

   - `SELECT IF(TRUE, t, NULL) FROM t` and `SELECT r FROM (SELECT a, b FROM t) AS r` have the type `exp.DataType.build("STRUCT<a INT, b INT>")` when `KIND` is `"INT"`, and `exp.DataType.build("UNKNOWN")` when `KIND` is `"UNKNOWN"`.

4. Re-annotation must not reuse stale results (this holds today only because the struct type is not inferred at all; it must still hold once it is). When a tree that was already annotated is modified and annotated again with `overwrite_types=True`, the types reflect the modified tree; this also holds for a `.copy()` of the annotated tree:

   ```python
   tree = annotate_types(parse_one("SELECT (SELECT AS STRUCT 1 AS x) AS value", dialect="bigquery"), dialect="bigquery")
   tree.find(exp.Literal).replace(exp.column("unknown"))
   annotate_types(tree, dialect="bigquery", overwrite_types=True)
   tree.selects[0].is_type(exp.DType.UNKNOWN)   # True
   ```

Existing type annotation results that do not involve row values must stay as they are.
