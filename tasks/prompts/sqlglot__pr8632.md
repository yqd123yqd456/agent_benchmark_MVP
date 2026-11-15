MySQL `STD`, `STDDEV` and `VARIANCE` are transpiled as sample instead of population statistics

In MySQL, `STDDEV` and `VARIANCE` are population functions (synonyms of `STDDEV_POP` and `VAR_POP`), and so is `STD`. sqlglot treats the bare names as the sample versions, and does not recognise `STD` at all, so results change when transpiling to or from MySQL.

```python
import sqlglot
sqlglot.transpile("SELECT STDDEV(x), VARIANCE(x)", read="mysql", write="duckdb")
# currently: ['SELECT STDDEV(x), VARIANCE(x)']       expected: ['SELECT STDDEV_POP(x), VAR_POP(x)']

sqlglot.transpile("SELECT STDDEV(x), VARIANCE(x)", read="duckdb", write="mysql")
# currently: ['SELECT STDDEV(x), VARIANCE(x)']       expected: ['SELECT STDDEV_SAMP(x), VAR_SAMP(x)']
```

Expected behaviour, for MySQL and the dialects derived from it (StarRocks, Doris, SingleStore):

- Reading: `STD(x)`, `STDDEV(x)` and `VARIANCE(x)` are population statistics, so they are written as `STDDEV_POP(x)`, `STDDEV_POP(x)` and `VAR_POP(x)` for DuckDB.
- Writing: sample standard deviation and sample variance are written as `STDDEV_SAMP(x)` and `VAR_SAMP(x)`, population variance as `VAR_POP(x)`.
- The explicit names `STDDEV_POP`, `VAR_POP`, `STDDEV_SAMP` and `VAR_SAMP` round-trip unchanged in MySQL.
