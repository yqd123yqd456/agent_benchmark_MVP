Type annotation: covariance and percentile aggregates (including `WITHIN GROUP`) have no type

`sqlglot.optimizer.annotate_types.annotate_types` leaves the type of `COVAR_POP`, `COVAR_SAMP`, `PERCENTILE_CONT`, `PERCENTILE_DISC` and of the ordered-set form `<aggregate> WITHIN GROUP (ORDER BY ...)` as `UNKNOWN`.

```python
from sqlglot import parse_one
from sqlglot.optimizer.qualify import qualify
from sqlglot.optimizer.annotate_types import annotate_types

schema = {"tbl": {"int_col": "INT", "bigint_col": "BIGINT", "double_col": "DOUBLE", "str_col": "STRING"}}

def typ(sql, dialect=None):
    query = parse_one("SELECT " + sql + " AS c FROM tbl", read=dialect)
    query = annotate_types(qualify(query, schema=schema, dialect=dialect), schema=schema, dialect=dialect)
    return query.selects[0].type.sql(dialect)

typ("COVAR_POP(int_col, int_col)")                               # actual: UNKNOWN   expected: DOUBLE
typ("PERCENTILE_DISC(0.5) WITHIN GROUP (ORDER BY bigint_col)")   # actual: UNKNOWN   expected: BIGINT
```

Expected behaviour

- `COVAR_POP(a, b)` and `COVAR_SAMP(a, b)` are `DOUBLE` for any argument types.
- `PERCENTILE_CONT` is `DOUBLE` (it interpolates), also in the form `PERCENTILE_CONT(0.5) WITHIN GROUP (ORDER BY col)`, whatever the type of `col`.
- `PERCENTILE_DISC` returns one of the input values, so `PERCENTILE_DISC(0.5) WITHIN GROUP (ORDER BY col)` has the type of the sort expression: `INT` for an `INT` column, `BIGINT` for `BIGINT`, `DOUBLE` for `DOUBLE`.
- In general a `WITHIN GROUP` expression has the type of the aggregate it wraps; `PERCENTILE_DISC` is the case where that type comes from the `ORDER BY` expression.
- Hive, Spark 2, Spark and Databricks: `PERCENTILE_DISC` is always `DOUBLE` in these dialects, so `typ("PERCENTILE_DISC(0.5) WITHIN GROUP (ORDER BY int_col)", "spark")` is `DOUBLE`; `PERCENTILE_CONT ... WITHIN GROUP` is `DOUBLE` there as well.
- DuckDB: the two-argument form `QUANTILE_DISC(col, 0.5)` (which DuckDB also accepts spelled `PERCENTILE_DISC(col, 0.5)`) has the type of `col`, e.g. `INT` for `int_col`; the `WITHIN GROUP` form follows the general rule above.
- Types that are already inferred today do not change, e.g. `typ("STDDEV(int_col)")` stays `DOUBLE`, and dialects that already type these functions keep their results.
