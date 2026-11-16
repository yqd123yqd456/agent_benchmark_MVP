BigQuery pipe syntax: the DISTINCT pipe operator is not supported

BigQuery's pipe syntax has a `|> DISTINCT` operator that removes duplicate rows from the current result while keeping all of its columns. sqlglot rewrites other pipe operators into ordinary SQL, but rejects this one:

```python
import sqlglot
sqlglot.parse_one("SELECT col1 FROM artificial_data |> DISTINCT", read="bigquery")
# ParseError: Unsupported pipe syntax operator: 'DISTINCT'.
```

Expected behaviour

`|> DISTINCT` (it takes no arguments) must be parsed in the `bigquery` dialect and rewritten like the other pipe operators: it makes the query built so far a `SELECT DISTINCT`, without introducing an extra CTE or subquery of its own. Other operators in the pipeline behave as they do today. Exact BigQuery output:

- `FROM x |> DISTINCT` -> `SELECT DISTINCT * FROM x`
- `FROM x |> SELECT x1, x2 |> DISTINCT` -> `WITH __tmp1 AS (SELECT x1, x2 FROM x) SELECT DISTINCT * FROM __tmp1` (the same as today's output for `FROM x |> SELECT x1, x2`, plus `DISTINCT`)

A following `|> WHERE` is applied to that same `SELECT DISTINCT` query, as it would be without `DISTINCT`. When the pipeline input is a set operation such as `SELECT ... UNION ALL SELECT ...`, the input is wrapped as a subquery and the result is `SELECT DISTINCT * FROM (<set operation>)`.

Pipelines without `DISTINCT` must keep their current output.
