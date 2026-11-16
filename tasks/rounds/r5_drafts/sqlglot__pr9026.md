Generator: creating generators leaks memory in compiled (mypyc) builds because `SELECT_KINDS` is declared as an instance attribute

sqlglot can be compiled with mypyc. In a compiled build, every call of `Dialect.get_or_raise(name).generator()` leaks a small allocation: memory grows without bound when generators are created repeatedly (for example once per transpiled statement). The leaked objects are tuples, which the garbage collector stops tracking, so object counts from `gc` do not show the leak; `tracemalloc` does.

Cause

The generator setting `SELECT_KINDS` (the `SELECT AS <kind>` kinds a dialect supports, e.g. `("STRUCT", "VALUE")`, or `()` for most dialects) is a per-class constant, but it is annotated as a plain attribute (`tuple[str, ...]`) on the base generator class and again on every dialect generator that overrides it. mypyc treats such an annotated assignment in a class body as an instance attribute with a default value, so each generated constructor stores the default tuple on the new instance, and that reference is leaked. All other class-level generator settings are declared as class variables and do not have this problem.

Expected behaviour

- `SELECT_KINDS` is declared as a class variable (`typing.ClassVar[tuple[str, ...]]`) once, on the base `Generator` class.
- No dialect generator class re-declares the annotation; the classes that override the value (all dialects whose generators set it, among them Athena, ClickHouse, Dremio, Drill, Druid, DuckDB, Exasol, Hive, MySQL, Oracle, Postgres, Presto, Snowflake, SQLite, Tableau, Teradata, T-SQL) only assign it and inherit the declaration.
- The values do not change: every dialect keeps exactly the `SELECT_KINDS` value it has today, and generated SQL is identical.
- For every built-in dialect (`sqlglot.dialects.Dialects`), constructing generators repeatedly must not retain memory: after a warm-up of 100 `dialect.generator()` calls and `gc.collect()`, another 1000 calls followed by `gc.collect()` must increase `tracemalloc.get_traced_memory()[0]` by less than 1024 bytes.

Note: in an uncompiled (pure Python) installation the leak does not occur and the memory requirement already holds; there the change is only visible in the class annotations, e.g. `sqlglot.generator.Generator.__annotations__["SELECT_KINDS"]` must be a `ClassVar` annotation and `"SELECT_KINDS"` must not appear in the `__annotations__` of the dialect generator classes.
