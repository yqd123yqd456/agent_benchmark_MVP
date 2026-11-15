Postgres: function parameter modes (`IN`, `OUT`, `INOUT`, `VARIADIC`) are not supported in `CREATE FUNCTION`

As per the PostgreSQL documentation, a function parameter is `[ argmode ] [ argname ] argtype [ { DEFAULT | = } default_expr ]`, where `argmode` is one of `IN`, `OUT`, `INOUT` or `VARIADIC`. Providing a mode makes sqlglot raise:

```python
>>> from sqlglot import parse_one
>>> parse_one("CREATE OR REPLACE FUNCTION foo (INOUT id uuid)", dialect="postgres")
sqlglot.errors.ParseError: Expecting )
```

Expected behaviour (read and write dialect `postgres`): parameter modes are parsed and written back, so that statements such as the following round-trip unchanged

- `CREATE FUNCTION foo(a INT, OUT b INT, INOUT c VARCHAR, VARIADIC d INT[])`
- `CREATE FUNCTION foo(IN a INT DEFAULT 0, OUT b INT)`

Because the parameter name is optional, a mode keyword directly followed by a type is a parameter *name*, not a mode: `CREATE FUNCTION foo(out INT)` declares a parameter called `out` and must round-trip unchanged (the same holds for `inout` and `variadic`). Parameters without a mode, type normalisation (e.g. `uuid` is written as `UUID`) and default expressions must behave as they do today.
