ClickHouse: support refreshable materialized views (`CREATE MATERIALIZED VIEW ... REFRESH ...`)

ClickHouse materialized views can be refreshed on a schedule (https://clickhouse.com/docs/materialized-view/refreshable-materialized-view):

```
CREATE MATERIALIZED VIEW [IF NOT EXISTS] name [ON CLUSTER cluster]
REFRESH EVERY|AFTER interval [OFFSET interval]
[RANDOMIZE FOR interval]
[DEPENDS ON view [, view ...]]
[SETTINGS name = value [, ...]]
[APPEND]
[TO db.table] [(columns)]
AS SELECT ...
```

sqlglot's ClickHouse dialect does not understand the `REFRESH` clause; such statements are not parsed into a structured `CREATE` statement.

Expected behaviour (read and write dialect `clickhouse`)

Statements with a refresh clause are parsed into an `exp.Create` node (not an `exp.Command`) and are generated unchanged. The clause consists of the parts shown above, in that order:

- a schedule `EVERY <n> <unit>` or `AFTER <n> <unit>`, optionally followed by `OFFSET` with one or more `<n> <unit>` pairs and by `RANDOMIZE FOR <n> <unit>`; units are written as given (`SECOND`, `MINUTE`, `HOUR`, `DAY`, `MONTH`, ...);
- `DEPENDS ON` with a comma-separated list of (optionally qualified) view names; `DEPENDS ON` may also appear without a schedule;
- `SETTINGS name = value`;
- `APPEND`, followed by the usual `TO db.table` target;
- an optional column list such as `(id UInt64)` before `AS`.

Examples that must round-trip:

- `CREATE MATERIALIZED VIEW v REFRESH EVERY 30 SECOND AS SELECT 1`
- `CREATE MATERIALIZED VIEW v ON CLUSTER '{cluster}' REFRESH EVERY 1 MONTH OFFSET 5 DAY 2 HOUR RANDOMIZE FOR 1 HOUR DEPENDS ON db.x, db.y SETTINGS refresh_retries = 5 APPEND TO db.t AS SELECT 1`

A `REFRESH` keyword that is followed by neither a schedule nor `DEPENDS ON` is not valid: `CREATE MATERIALIZED VIEW v REFRESH AS SELECT 1` keeps the existing fallback, i.e. it is returned as an `exp.Command` with the usual "unsupported syntax" warning and its text is preserved. Materialized views without a refresh clause (`CREATE MATERIALIZED VIEW v TO db.t AS SELECT 1`) are unchanged.
