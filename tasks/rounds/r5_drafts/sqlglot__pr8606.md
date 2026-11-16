Oracle: alternative quoting accepts too few delimiters, and national alternative-quoted literals (`nq'[...]'`) are not supported

Oracle's alternative quoting mechanism writes a string literal as `q'<d>text<d'>'` (prefix `q` or `Q`), so that quotes inside the text need no escaping. sqlglot's Oracle dialect supports it only for the bracket pairs and a limited set of punctuation delimiters, and it does not support the national-character variant at all.

1. Delimiters

The opening delimiters `[`, `{`, `(`, `<` close with `]`, `}`, `)`, `>` (already supported). Every other printable, non-whitespace ASCII character must be accepted as a delimiter that closes with the same character: all ASCII letters (case-sensitive, `a` closes with `a`), all digits, and all ASCII punctuation, including the closing brackets `]`, `}`, `)`, `>` themselves and the single quote. The literal ends at the first occurrence of the closing delimiter that is directly followed by `'`.

Each of these must be read by Oracle and generated as `SELECT 'it''s' FROM dual`; today they raise an error:

- `SELECT q']it's]' FROM dual`, `SELECT q')it's)' FROM dual`
- `SELECT q''it's'' FROM dual` (the delimiter is the single quote)
- `SELECT q'ait'sa' FROM dual`, `SELECT Q'Ait'sA' FROM dual`, `SELECT q'0it's0' FROM dual`

Existing behaviour stays: the content is taken verbatim (no escape processing: `q'[a''b]'` is the five characters `a''b` and is generated as `'a''''b'`; `q'|\n|'` contains a backslash and an `n`), `q'[a]b]'` is `a]b`, a `;` inside the literal does not end the statement, and plain identifiers named `q` or `nq` are still identifiers.

2. National alternative quoting

The prefixes `nq`, `nQ`, `Nq`, `NQ` introduce a national-character literal with the same delimiter rules and the same verbatim content rules as above. Such a literal must be parsed into the same node as an ordinary national literal `N'...'` and is therefore generated as `N'...'` with quotes escaped:

- `SELECT nq'[it's]' FROM dual` -> `SELECT N'it''s' FROM dual` (same for `NQ'!it's!'`, `Nq''it's''`, `nQ'Ait'sA'`, `nq'0it's0'`, `nq']it's]'`)
- `SELECT nq'[a''b]' FROM dual` -> `SELECT N'a''''b' FROM dual`
- `SELECT nq'[a]b]' FROM dual` -> `SELECT N'a]b' FROM dual`
- `SELECT nq'[]' FROM dual` -> `SELECT N'' FROM dual`
- multi-line and non-ASCII content is preserved: `nq'[é漢]'` -> `N'é漢'`

The literal's text must never be interpreted as a keyword: `SELECT TRIM(nq'[both]')` is `SELECT TRIM(N'both')` (the word `both` is the string to trim, not the `BOTH` trim option).

3. Anonymizer

`sqlglot.anonymize` treats a national alternative-quoted literal like the other string literals: the content is replaced and the prefix, quotes and delimiters of the source text are kept. With `from sqlglot.anonymize import anonymize, render`, `render(sql, anonymize(sql, "oracle"), "oracle")` for `sql = "SELECT nq'[secret]'"` is `SELECT nq'[aaaaaa]'` (today: `SELECT aa'aaaaaaab'`).

Interface contract (checked by the tests)

- For `SELECT nq'[...]' FROM dual` parsed with `read="oracle"`, the projection (`expression.expressions[0]`) is an `exp.National` node.
- Only the Oracle dialect changes; other dialects' string literals are unaffected.
