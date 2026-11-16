Oracle: support partition selection on table references and flashback (`AS OF SCN` / `AS OF TIMESTAMP`) queries

The Oracle dialect cannot parse two clauses that may follow a table name. Read and write dialect is `oracle` unless stated otherwise.

1. Partition selection in queries

`table PARTITION(name)` and `table SUBPARTITION(name)` select one partition; an alias may follow the clause. These must round-trip:

- `SELECT * FROM "SH"."SALES" SUBPARTITION("P1") s`
- `SELECT s.col1 FROM sales PARTITION(p1) s JOIN sales SUBPARTITION(sp1) t ON s.id = t.id`

A space before the parenthesis is accepted and removed: `PARTITION ("P1")` is generated as `PARTITION("P1")`.

2. Partition selection in `INSERT`

`INSERT INTO table PARTITION(name) [alias] [(columns)] ...` and the `SUBPARTITION` form must round-trip; the partition clause comes before the alias, for example `INSERT INTO "SH"."SALES" SUBPARTITION("P1") s (col1) VALUES (1)` and `INSERT INTO sales PARTITION(p1) (col1) SELECT col1 FROM source`. Existing behaviour must be kept: in `INSERT INTO sales s (col1) VALUES (1)` the word `s` is an alias, and a quoted `"PARTITION"` after the table name is an alias too.

3. Flashback queries

`table AS OF SCN <expr>` and `table AS OF TIMESTAMP <expr>` read the table as of a system change number or a point in time. `<expr>` is an arbitrary expression and needs no parentheses: `123456`, `:scn`, `123456 + 1`, `SYSDATE - 1 / 24`, `SYSTIMESTAMP - INTERVAL '1' HOUR`, a `TO_TIMESTAMP(...)` call. The clause comes after a partition clause and after `SAMPLE (...)`, and before the alias:

- `SELECT * FROM sales SUBPARTITION(sp1) SAMPLE (10) AS OF TIMESTAMP SYSDATE - 1 s WHERE s.id = 1` round-trips.
- From BigQuery, `SELECT * FROM sales AS s FOR SYSTEM_TIME AS OF '2026-10-10 12:00:00'` becomes `SELECT * FROM sales AS OF TIMESTAMP '2026-10-10 12:00:00' s` in Oracle, and the Oracle statement is generated back to the BigQuery one.
- From Spark, `SELECT * FROM sales TIMESTAMP AS OF '2026-10-10 12:00:00' TABLESAMPLE (10 PERCENT) AS s` becomes `SELECT * FROM sales SAMPLE (10) AS OF TIMESTAMP '2026-10-10 12:00:00' s`.

Interface contract (checked by the tests)

- Partition selection is stored on the `exp.Table` node in `args["partition"]` as an `exp.Partition`. Its `args["subpartition"]` is exactly `True` for `SUBPARTITION` and exactly `False` for `PARTITION` (the key is present in both cases). `partition.expressions[0]` is the partition name with its quoting preserved (`p1`, `"P1"`). The table alias is the alias written after the clause (empty if none).
- For `INSERT` with a column list, `insert.this` is an `exp.Schema` whose `expressions` are the columns, and the `exp.Table` inside it carries the partition and alias as above.
- A flashback clause is stored on the `exp.Table` node in `args["version"]` as an `exp.Version` with `this` = the string `"SCN"` or `"TIMESTAMP"`, `kind` = the string `"AS OF"`, and `expression` = the parsed expression.
- The Oracle generator writes such a node as `AS OF <this> <expression>`: `exp.Version(this="SCN", kind="AS OF", expression=exp.Literal.number(123456)).sql("oracle")` is `AS OF SCN 123456`.
