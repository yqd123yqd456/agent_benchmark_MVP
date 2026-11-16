ClickHouse: support `ASSUME` constraints and ClickHouse's forms of `CHECK` constraints in `CREATE TABLE`

ClickHouse table definitions can contain named constraints of two kinds (https://clickhouse.com/docs/sql-reference/statements/create/table#constraints):

```sql
CREATE TABLE t (a UInt32, CONSTRAINT a_constraint CHECK a < 10) ENGINE=MergeTree ORDER BY a
CREATE TABLE t (a UInt32, CONSTRAINT c1 ASSUME (a > 5)) ENGINE=MergeTree ORDER BY a
```

The ClickHouse dialect does not know `ASSUME` at all, and it handles `CHECK` only in the form of standard SQL. Read and write dialect is `clickhouse`.

Expected behaviour

- `CONSTRAINT <name> ASSUME <condition>` is supported next to `CONSTRAINT <name> CHECK <condition>`.
- For both kinds the parentheses around the condition are optional on input. The output always has them: `CHECK (<condition>)`, `ASSUME (<condition>)`.
- For both kinds the parenthesized content may be a query instead of a boolean expression, e.g. `CHECK (SELECT 1)`. It is generated back as written, with a single pair of parentheses.
- `check` and `assume` remain usable as column names: in a column list, `check UInt32` and `assume UInt32` are column definitions, not constraints.

Examples

Round-trip unchanged:

- `CREATE TABLE t (a UInt32, CONSTRAINT a_constraint CHECK (a < 10)) ENGINE=MergeTree ORDER BY a`
- `CREATE TABLE t (a UInt32, CONSTRAINT c1 ASSUME (a > 5)) ENGINE=MergeTree ORDER BY a`
- `CREATE TABLE t (a UInt32, CONSTRAINT t CHECK (SELECT 1)) ENGINE=MergeTree ORDER BY a`
- `CREATE TABLE t (a UInt32, CONSTRAINT t ASSUME (SELECT 1)) ENGINE=MergeTree ORDER BY a`
- `CREATE TABLE t (check UInt32)`
- `CREATE TABLE t (assume UInt32)`

Rewritten:

- `CREATE TABLE t (a UInt32, CONSTRAINT a_constraint CHECK a < 10) ENGINE=MergeTree ORDER BY a` -> `CREATE TABLE t (a UInt32, CONSTRAINT a_constraint CHECK (a < 10)) ENGINE=MergeTree ORDER BY a`
- `CREATE TABLE t (a UInt32, CONSTRAINT c1 ASSUME a > 5) ENGINE=MergeTree ORDER BY a` -> `CREATE TABLE t (a UInt32, CONSTRAINT c1 ASSUME (a > 5)) ENGINE=MergeTree ORDER BY a`

Compatibility

`CHECK` constraints of the other dialects, and the other ClickHouse constraints (`INDEX`, `CODEC`, `PRIMARY KEY`, ...), must be parsed and generated as before.
