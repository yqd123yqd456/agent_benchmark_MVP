SQLite: modifiers after a parenthesized query produce invalid SQL

Transpiling to SQLite leaves `ORDER BY` / `LIMIT` / `OFFSET` that follow a parenthesized query outside the parentheses, which SQLite rejects:

```python
sqlglot.transpile("SELECT 3 UNION ALL ((SELECT 2 INTERSECT SELECT 2) ORDER BY 1)", read="postgres", write="sqlite")[0]
# actual:   SELECT 3 UNION ALL SELECT * FROM ((SELECT 2 INTERSECT SELECT 2) ORDER BY 1 NULLS LAST)
# expected: SELECT 3 UNION ALL SELECT * FROM (SELECT 2 INTERSECT SELECT 2 ORDER BY 1 NULLS LAST)
```

Expected SQLite output (exact strings are checked):

- `ORDER BY`, `LIMIT`, `OFFSET` and a leading `WITH` of a parenthesized query move onto the enclosed query and the grouping parentheses disappear: `(SELECT 1) LIMIT 1` -> `SELECT 1 LIMIT 1`. Nested groupings merge level by level.
- Where the grouped query is a set-operation operand, a `FROM` subquery or a scalar subquery, the existing wrapper (`SELECT * FROM (...)`, `(...) AS t`, `(...)`) stays and contains the merged query.
- Conflict: if the enclosed query already has a clause of the same kind as an outer one (`ORDER BY`, `LIMIT`, `OFFSET`, `WITH`), nothing is merged and the enclosed query is selected from: `(SELECT 1 AS x UNION ALL SELECT 2 LIMIT 1) LIMIT 2` (read as MySQL) -> `SELECT * FROM (SELECT 1 AS x UNION ALL SELECT 2 LIMIT 1) LIMIT 2`. An outer `WITH` stays in front of that `SELECT`.
- `OFFSET` without `LIMIT`, or with `LIMIT ALL`, is written `LIMIT -1 OFFSET n`, also for set operations and merged queries: `(SELECT 1 UNION ALL SELECT 2) OFFSET 1` -> `SELECT 1 UNION ALL SELECT 2 LIMIT -1 OFFSET 1`.

Unchanged: the `NULLS LAST` / `NULLS FIRST` PostgreSQL input already gets, and `SELECT 1 LIMIT ALL OFFSET 1` -> `SELECT 1 LIMIT -1 OFFSET 1`.
