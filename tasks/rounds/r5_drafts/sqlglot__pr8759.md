DuckDB: support the explicit join type syntax `JOIN BY (TYPE <type>)`

DuckDB lets a query name the join type explicitly:

```sql
SELECT * FROM a JOIN BY (TYPE left) b ON a.id = b.id
```

sqlglot's DuckDB dialect raises a `ParseError` for this. Read and write dialect is `duckdb` unless stated otherwise.

Accepted types

`<type>` is one of `inner`, `left`, `right`, `full`, `semi`, `anti`, `right_semi`, `right_anti`, `mark`, `single`, in any letter case, each optionally with the suffix `_JOIN` (`left_JOIN`, `right_semi_JOIN`, ...). The clause is followed by an ordinary table reference and an optional `ON` or `USING` condition, and further joins may follow.

Normalization

The explicit type is stored on the ordinary join node exactly as the equivalent keyword join would be, and is generated in the keyword form wherever DuckDB has one:

| type | `join.side` | `join.kind` | DuckDB output |
|---|---|---|---|
| `inner` | `""` | `"INNER"` | `INNER JOIN` |
| `left` / `right` / `full` | `"LEFT"` / `"RIGHT"` / `"FULL"` | `""` | `LEFT JOIN` / `RIGHT JOIN` / `FULL JOIN` |
| `semi` / `anti` | `""` | `"SEMI"` / `"ANTI"` | `SEMI JOIN` / `ANTI JOIN` |
| `right_semi` / `right_anti` | `"RIGHT"` | `"SEMI"` / `"ANTI"` | `JOIN BY (TYPE RIGHT_SEMI)` / `JOIN BY (TYPE RIGHT_ANTI)` |
| `mark` / `single` | `""` | `"MARK"` / `"SINGLE"` | `JOIN BY (TYPE MARK)` / `JOIN BY (TYPE SINGLE)` |

The last two rows have no keyword form in DuckDB, so the explicit syntax is kept, with the type in upper case and without the `_JOIN` suffix. Examples:

- `SELECT * FROM a JOIN BY (TYPE inner) b ON a.id = b.id JOIN c ON b.id = c.id` -> `SELECT * FROM a INNER JOIN b ON a.id = b.id JOIN c ON b.id = c.id`
- `SELECT * FROM a JOIN BY (TYPE right_semi_JOIN) b ON a.id = b.id` -> `SELECT * FROM a JOIN BY (TYPE RIGHT_SEMI) b ON a.id = b.id`
- `SELECT a.id, __mark_join_marker FROM a JOIN BY (TYPE MARK) b ON a.id = b.id` round-trips unchanged.
- `SELECT * FROM a JOIN BY (TYPE left) b USING (id)` -> `SELECT * FROM a LEFT JOIN b USING (id)` in DuckDB and in Postgres.

The DuckDB output must parse back (as DuckDB) to a tree equal to the one it was generated from, for every type above.

Table names after the clause

The word that follows `JOIN BY (TYPE ...)` is the table name, even if it is a word that the generic join grammar treats specially. In particular tables named `directed` and `straight_join` must work:

- `SELECT * FROM a JOIN BY (TYPE INNER) directed AS b ON a.id = b.id` -> `SELECT * FROM a INNER JOIN directed AS b ON a.id = b.id`
- `SELECT * FROM a JOIN BY (TYPE INNER) straight_join AS b ON a.id = b.id` -> `SELECT * FROM a INNER JOIN straight_join AS b ON a.id = b.id`

and those outputs must themselves parse back to the same tree in DuckDB (as they do today).

Interface contract (checked by the tests)

- The join is an `exp.Join` in `select.args["joins"]`; its `side` and `kind` properties return the strings in the table above (empty string when not set).
- Joins written with keywords (`INNER JOIN`, `LEFT JOIN`, `SEMI JOIN`, plain `JOIN`, `ASOF JOIN`, ...) keep their current parse and output in DuckDB, and other dialects' join output is unchanged.
