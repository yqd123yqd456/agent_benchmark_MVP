Exasol: `LOCAL.` prefix is not added when a select alias is referenced with different casing

The Exasol generator prefixes references to select-list aliases in `WHERE`, `GROUP BY` and `HAVING` with `LOCAL.`. This only happens when the reference is written with exactly the same casing as the alias, although unquoted identifiers are case-insensitive in Exasol.

Expected behaviour (read and write dialect `exasol`, input -> output):

- `SELECT YEAR(a_date) AS A_YEAR FROM my_table WHERE a_year > 2020` -> `SELECT YEAR(a_date) AS A_YEAR FROM my_table WHERE LOCAL.A_YEAR > 2020`
- `SELECT SUM(amount) AS Total FROM my_table HAVING TOTAL > 10000` -> `SELECT SUM(amount) AS Total FROM my_table HAVING LOCAL.Total > 10000`

Currently both statements are returned without the `LOCAL.` prefix. Note that the generated reference uses the alias as it is written in the select list. Existing behaviour for same-case references and for quoted identifiers such as `"LOCAL"` must not change.
