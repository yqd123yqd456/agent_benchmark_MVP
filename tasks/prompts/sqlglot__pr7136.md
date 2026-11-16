Exasol: support `REGEXP_LIKE` as a binary predicate

In Exasol, `REGEXP_LIKE` is not a function call but an infix predicate: `col REGEXP_LIKE pattern`. sqlglot cannot parse this form with `read="exasol"` (`ParseError`), and when writing Exasol it emits the function form `REGEXP_LIKE(a, 'x')`.

There is also a difference in meaning: Exasol's `REGEXP_LIKE` must match the whole string, while the regex predicates of other dialects (`RLIKE`, `REGEXP`, Presto's `REGEXP_LIKE(a, p)`) match any part of it.

Expected behaviour

- Reading Exasol: `<expr> REGEXP_LIKE <pattern>` parses as a regex match. Exasol to Exasol it round-trips unchanged, e.g. `SELECT x REGEXP_LIKE '.*pattern.*'`. The pattern is not altered when read from Exasol, so written to other dialects it is kept as is: `SELECT a REGEXP_LIKE '.*x.*'` gives `SELECT a RLIKE '.*x.*'` in Hive and `SELECT REGEXP_LIKE(a, '.*x.*')` in Presto.
- Writing Exasol: a regex match is always written in the infix form. When it was read from another dialect, the pattern is wrapped with `.*` on both sides to keep partial-match semantics; for a string literal the wrapping is done inside the literal. Reading Hive `SELECT a RLIKE 'x'` and writing Exasol gives exactly `SELECT a REGEXP_LIKE '.*x.*'`. The same applies to the other partial-match spellings, such as `a REGEXP 'x'` and the function form `REGEXP_LIKE(a, 'x')` of Presto.

Regex output between other dialects (for example Hive to Presto) must not change.
