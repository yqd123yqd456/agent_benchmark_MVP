Postgres: `CAST(x AS "char")` is parsed as `CHAR`, so the one-byte `"char"` type becomes `bpchar`

```python
import sqlglot
print(sqlglot.parse_one('SELECT CAST(65 AS "char")', read="postgres").sql(dialect="postgres"))
# currently: SELECT CAST(65 AS CHAR)
```

In PostgreSQL the quoted type name `"char"` is a one-byte type that is distinct from `CHAR` (`bpchar`): `CAST(65 AS "char")` returns `A`, `CAST(65 AS CHAR)` returns `6`. Quoting is the only way to name it, so dropping the quotes changes the result.

Resolving other quoted type names is deliberate and must stay: `1::"int"` is still written as `CAST(1 AS INT)`.

Expected behaviour (read and write dialect `postgres`):

- `CAST(65 AS "char")` round-trips unchanged, and `65::"char"` is written as `CAST(65 AS "char")`; the same holds for arrays of the type (`"char"[]`).
- The match is case sensitive: `CAST(x AS "CHAR")` is still written as `CAST(x AS CHAR)`.
- The parsed type is a user-defined type (`DataType.Type.USERDEFINED`), the representation sqlglot already uses for other quoted user-defined type names.
- Dialects derived from Postgres that do not have this type (e.g. Redshift) keep their current behaviour.
