Oracle: generated `PIVOT` / `UNPIVOT` clauses are rejected by the database

The Oracle generator writes two things in a `PIVOT` / `UNPIVOT` clause that Oracle does not accept:

1. Qualified column names in the `FOR` clause and in the `IN` list (ORA-01748, only simple column names are allowed there).
2. The keyword `AS` before the alias of the pivot operator (ORA-03048).

Expected behaviour when generating Oracle SQL (`write="oracle"`)

- Column references in the `FOR` part and in the `IN` list of a `PIVOT` or `UNPIVOT` are written without their table qualifier. Everything else in these parts is unchanged (for example value aliases such as `'a' AS a` in the `IN` list stay).
- The aggregate expressions of a `PIVOT` keep their qualifiers.
- The alias of the `PIVOT` / `UNPIVOT` operator is written without `AS`.

Examples (read with the default dialect, write `oracle`):

- `SELECT * FROM t UNPIVOT(revenue FOR month IN (t.jan, t.feb)) AS u` -> `SELECT * FROM t UNPIVOT(revenue FOR month IN (jan, feb)) u`
- `SELECT * FROM t PIVOT(SUM(t.val) FOR t.cat IN ('a' AS a)) AS p` -> `SELECT * FROM t PIVOT(SUM(t.val) FOR cat IN ('a' AS a)) p`

The optimizer's `qualify` rule qualifies the columns of the `IN` list in the syntax tree; these qualifiers must not appear in the generated Oracle SQL either:

```python
from sqlglot import parse_one
from sqlglot.optimizer.qualify import qualify

qualify(
    parse_one("SELECT * FROM t UNPIVOT(revenue FOR month IN (jan, feb))", dialect="oracle"),
    schema={"t": {"id": "int", "jan": "int", "feb": "int"}},
    dialect="oracle",
).sql(dialect="oracle")
# 'SELECT "T"."ID" AS "ID", "T"."MONTH" AS "MONTH", "T"."REVENUE" AS "REVENUE" FROM "T" "T" UNPIVOT("REVENUE" FOR "MONTH" IN ("JAN", "FEB")) "T"'
```

Compatibility

Other dialects are not affected: they keep `AS` before the pivot alias and keep their current handling of qualifiers (Spark already removes qualifiers from the `FOR` part and keeps doing so: `SELECT * FROM tbl PIVOT (SUM(tbl.sales) FOR tbl.quarter IN ('Q1', 'Q2'))` -> `SELECT * FROM tbl PIVOT(SUM(tbl.sales) FOR quarter IN ('Q1', 'Q2'))`; the default dialect keeps `IN (t.jan, t.feb)) AS u` in the first example above). The syntax tree returned by `qualify` does not change, only the Oracle text.
