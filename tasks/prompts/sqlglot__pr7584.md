DuckDB: parameterized BigQuery `BIGNUMERIC` / `BIGDECIMAL` is generated as invalid `DECIMAL(38, 5)(p, s)`

BigQuery's `BIGNUMERIC` (alias `BIGDECIMAL`) has no DuckDB counterpart and is written as `DECIMAL(38, 5)`. When the source type carries its own precision and scale, the DuckDB output contains both parameter lists:

```python
import sqlglot
sqlglot.transpile("DECLARE x BIGNUMERIC(20, 4)", read="bigquery", write="duckdb")[0]
# current: 'DECLARE x DECIMAL(38, 5)(20, 4)'
```

Expected behaviour

A type that a dialect maps to another type with default parameters must get those defaults only when the source type has no parameters of its own. If the source type has parameters, they are used instead of the defaults.

For BigQuery `BIGNUMERIC` / `BIGDECIMAL` written to DuckDB:

- no parameters: `DECIMAL(38, 5)` as before (`SELECT CAST(1 AS BIGNUMERIC)` -> `SELECT CAST(1 AS DECIMAL(38, 5))`);
- with parameters: the given parameters are kept, `DECLARE x BIGNUMERIC(20, 4)` -> `DECLARE x DECIMAL(20, 4)`;
- DuckDB's `DECIMAL` allows at most precision 38 and scale 38. A numeric literal parameter above that maximum is capped to 38: `DECLARE x BIGNUMERIC(76, 38)` -> `DECLARE x DECIMAL(38, 38)`. Capping may be reported through the generator's usual "unsupported" warning mechanism, but with the default settings the statement must still be generated (no exception).

The same holds for `BIGDECIMAL(...)` as input and wherever the type appears (`DECLARE`, `CAST`, column definitions, array element types).

The BigQuery output is unchanged: `DECLARE x BIGDECIMAL(76, 38)` round-trips to BigQuery as `DECLARE x BIGNUMERIC(76, 38)`.

Other existing outputs that consist of a mapped type with default parameters must stay as they are, for example Snowflake `DECFLOAT` -> DuckDB `DECIMAL(38, 5)`, T-SQL `MONEY` / `SMALLMONEY` -> Spark `DECIMAL(15, 4)` / `DECIMAL(6, 4)`, and DuckDB `TIMESTAMP_MS` -> SingleStore `TIMESTAMP(6)`.
