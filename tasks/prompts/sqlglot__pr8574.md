Recursive CTEs: a `SEARCH` clause followed by a `CYCLE` clause, and `CYCLE ... TO ... DEFAULT ...`, fail to parse

After the CTE list of a recursive query, Oracle and Postgres (SQL standard) allow a `SEARCH` clause, a `CYCLE` clause, or both in this order:

```
WITH <ctes>
  [SEARCH {DEPTH | BREADTH} FIRST BY <column> SET <ordering column>]
  [CYCLE <column> SET <mark column> [TO <value> DEFAULT <value>] [USING <path column>]]
SELECT ...
```

SQLGlot currently supports a single clause after the CTE list (either `SEARCH ... SET col` or `CYCLE col SET col [USING col]`). It raises a `ParseError` when

- a `CYCLE` clause follows a `SEARCH` clause, or
- the `CYCLE` clause has the `TO <value> DEFAULT <value>` part (required in Oracle, optional in Postgres).

Expected behaviour

Both forms are parsed and generated in every dialect that already accepts these clauses (the tests use `oracle` and `postgres`). The generated order is `SEARCH` clause, then `CYCLE` clause; inside the `CYCLE` clause the order is `CYCLE <col> SET <col> [TO <value>] [DEFAULT <value>] [USING <col>]`. The values are ordinary expressions (`'Y'`, `'N'`, `1`, `0`).

With `cte` = `WITH t(n) AS (SELECT 1 FROM dual UNION ALL SELECT n + 1 FROM t WHERE n < 3)`, these Oracle statements round-trip unchanged:

- `<cte> CYCLE n SET is_cycle TO 'Y' DEFAULT 'N' SELECT n, is_cycle FROM t`
- `<cte> SEARCH DEPTH FIRST BY n SET o CYCLE n SET is_cycle TO 'Y' DEFAULT 'N' SELECT n, is_cycle FROM t ORDER BY o`

With `cte` = `WITH RECURSIVE sg(id, link) AS (SELECT g.id, g.link FROM graph AS g UNION ALL SELECT g.id, g.link FROM graph AS g, sg WHERE g.id = sg.link)`, these Postgres statements round-trip unchanged:

- `<cte> CYCLE id SET is_cycle TO 'Y' DEFAULT 'N' USING path SELECT * FROM sg`
- `<cte> SEARCH DEPTH FIRST BY id SET ordercol CYCLE id SET is_cycle USING path SELECT * FROM sg ORDER BY ordercol`

Must be kept

A single `SEARCH` clause and a single `CYCLE col SET col USING col` clause keep working and keep their current tree: a lone clause, also a lone `CYCLE` clause, is stored in `With.args["search"]`.

Interface contract (checked by the tests)

For a statement with both clauses, `select.args["with_"]` (an `exp.With`) has

- `args["search"]`: the `SEARCH` clause, an `exp.RecursiveWithSearch` whose `args["kind"]` is the string `"DEPTH"` or `"BREADTH"` (as today);
- `args["cycle"]`: the `CYCLE` clause, also an `exp.RecursiveWithSearch`, whose `args["kind"]` is the string `"CYCLE"`. `args["cycle"]` is absent/`None` when the statement has only one clause.

On the `exp.RecursiveWithSearch` node of a `CYCLE` clause, the value after `TO` is stored in `args["to"]` and the value after `DEFAULT` in `args["default"]`; for `TO 'Y' DEFAULT 'N'` they equal `exp.Literal.string("Y")` and `exp.Literal.string("N")`. The existing arguments are unchanged (`this` = cycle column, `expression` = mark column, `using` = path column).
