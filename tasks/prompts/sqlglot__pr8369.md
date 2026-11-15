`DETERMINISTIC` in `CREATE FUNCTION` is written as invalid `IMMUTABLE` for the Hive, Spark and Databricks dialects

```python
import sqlglot

sql = "CREATE FUNCTION f(col STRING) RETURNS STRING DETERMINISTIC RETURN col"
for d in ("databricks", "spark"):
    print(d, "->", sqlglot.parse_one(sql, read=d).sql(dialect=d))
# databricks -> CREATE FUNCTION f(col STRING) RETURNS STRING IMMUTABLE RETURN col
# spark -> CREATE FUNCTION f(col STRING) RETURNS STRING IMMUTABLE RETURN col
```

These engines only accept `DETERMINISTIC` / `NOT DETERMINISTIC` in that position, so the generated SQL fails with a syntax error at `IMMUTABLE`.

Expected behaviour: for the Hive family of dialects (Hive, Spark, Databricks) the determinism characteristic of a SQL function is written with the engine's own keywords, so that both the `DETERMINISTIC` and the `NOT DETERMINISTIC` form of the statement above round-trip unchanged. Other dialects keep their current output.
