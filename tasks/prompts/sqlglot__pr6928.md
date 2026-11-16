Dremio: generated SQL contains `TRY_CAST`, which Dremio does not support

Dremio has `CAST` but no `TRY_CAST`; a query containing `TRY_CAST(...)` fails there with a syntax error ("Encountered 'AS' ..."). sqlglot nevertheless writes `TRY_CAST` when generating Dremio SQL from an expression that is a "safe" cast. This happens not only for an explicit `TRY_CAST` in the source but also for dialects whose plain `CAST` is treated as a safe cast, such as Hive:

```python
from sqlglot import parse_one
parse_one("SELECT CAST(a AS FLOAT) / CAST(b AS FLOAT) FROM table1", read="hive").sql(dialect="dremio")
# actual:   SELECT TRY_CAST(a AS FLOAT) / NULLIF(TRY_CAST(b AS FLOAT), 0) FROM table1
# expected: SELECT CAST(a AS FLOAT) / NULLIF(CAST(b AS FLOAT), 0) FROM table1
```

Expected behaviour

When the target dialect is Dremio, a safe cast is always written as a plain `CAST(<expr> AS <type>)`; the output never contains `TRY_CAST`. The operand and the target type are rendered exactly as for an ordinary cast in Dremio. This applies regardless of the source dialect, including sqlglot's default dialect (no `read` argument), e.g. `SELECT TRY_CAST(x AS INT) FROM t` -> `SELECT CAST(x AS INT) FROM t`.

Unchanged behaviour

- An ordinary `CAST` read from Dremio still round-trips unchanged.
- Other target dialects still write `TRY_CAST` where they did before.
