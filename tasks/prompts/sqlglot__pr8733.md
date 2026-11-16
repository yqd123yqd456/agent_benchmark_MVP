Oracle: non-reserved words `SAMPLE`, `TABLESAMPLE` and `MATCH_RECOGNIZE` cannot be used as identifiers

Oracle does not reserve `SAMPLE`, `TABLESAMPLE` or `MATCH_RECOGNIZE`, so they are valid column names, CTE names and implicit (no `AS`) column aliases. With `read="oracle"` sqlglot fails on them, or silently produces wrong SQL:

```python
>>> sqlglot.parse_one("SELECT SUBSTR(MIN(SQL_ID || SQL_TEXT), 14, 120) SAMPLE FROM V$SQLAREA", read="oracle")
ParseError: Invalid expression / Unexpected token. Line 1, Col: 59.
>>> sqlglot.parse_one("SELECT COUNT(*) FROM t GROUP BY sample", read="oracle").sql("oracle")
'SELECT COUNT(*) FROM t GROUP BY SAMPLE ()'
```

Expected behaviour

In the Oracle dialect each of the three words is accepted as an ordinary identifier: as a column reference anywhere in a query (select list, `WHERE`, `GROUP BY`, `ORDER BY`), as a CTE name and the table reference to it, and as an implicit column alias. Oracle to Oracle, such queries are generated unchanged, the word unquoted and spelled as written; an implicit alias is written with `AS`:

- `SELECT 1 TABLESAMPLE FROM DUAL` -> `SELECT 1 AS TABLESAMPLE FROM DUAL`
- `SELECT SAMPLE, COUNT(*) FROM t GROUP BY SAMPLE ORDER BY SAMPLE` -> unchanged

Compatibility

- The real clauses keep working: a sample clause after a table (`FROM t SAMPLE (10)`) and `MATCH_RECOGNIZE (...)` after a table parse as before.
- `QUALIFY` and `FETCH` are out of scope and must not become aliases: `SELECT 1 FETCH FIRST 1 ROWS ONLY` must still round-trip unchanged.
