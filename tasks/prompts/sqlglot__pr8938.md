Redshift DISTKEY / SORTKEY / DISTSTYLE break transpilation to other dialects

`DISTKEY`, `SORTKEY` (including `COMPOUND SORTKEY`) and `DISTSTYLE` are Redshift-only table properties. Transpiling a Redshift `CREATE TABLE` that uses them to another dialect currently fails or produces invalid SQL:

```python
import sqlglot
sqlglot.transpile("CREATE TABLE t (a INT) DISTKEY(a) SORTKEY(a)", read="redshift", write="snowflake")
# ValueError: Unsupported expression type list
sqlglot.transpile("CREATE TABLE t (a INT) DISTKEY(a) DISTSTYLE ALL", read="redshift", write="snowflake")
# ['CREATE TABLE t (a INT) DISTKEY=a DISTSTYLE=ALL']
```

The same happens for postgres, databricks, tsql and others. (DuckDB already drops them.)

Expected behaviour

When the target dialect is not Redshift, these three properties are treated like any other property the target does not support: they are left out of the generated SQL and no exception is raised with the default settings. The rest of the statement is generated exactly as that dialect would generate it without the properties. Both calls above must return `CREATE TABLE t (a INT)`.

Must be kept

Redshift output is unchanged: a Redshift `CREATE TABLE` with these properties still round-trips with `DISTKEY(...)`, `[COMPOUND] SORTKEY(...)` and `DISTSTYLE ...` after the column list, e.g. `CREATE TABLE t (a INTEGER) SORTKEY(a)`.
