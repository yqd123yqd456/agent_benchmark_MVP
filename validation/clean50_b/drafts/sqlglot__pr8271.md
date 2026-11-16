Parser: GRANT / REVOKE with a missing privilege raises `ValueError` instead of `ParseError`

A `GRANT` or `REVOKE` statement whose privilege list is empty makes the parser crash with a plain `ValueError` from inside sqlglot. Code that handles `sqlglot.errors.ParseError` for invalid SQL does not catch it.

```python
from sqlglot import parse_one

parse_one("GRANT ON TABLE tbl TO bob")
# now: ValueError
# expected: sqlglot.errors.ParseError whose message contains "Expected privilege"
```

Expected behaviour

- Whenever a privilege is expected in a `GRANT` or `REVOKE` statement and none is present, parsing raises `ParseError` (at the default error level), and the error message contains the text `Expected privilege`.
- This applies to a completely missing list (`GRANT ON TABLE tbl TO bob`, `REVOKE ON TABLE tbl FROM bob`) and equally to an empty item anywhere in a comma-separated privilege list: a leading comma, a trailing comma before `ON`, or two consecutive commas (for example `GRANT SELECT, ON TABLE tbl TO bob`).
- Such statements must not be silently accepted, and must not be turned into a generic unparsed command.
- Valid statements are unchanged: `GRANT SELECT ON TABLE tbl TO bob` and `GRANT SELECT, UPDATE ON TABLE tbl TO bob` still parse and generate the same SQL.
