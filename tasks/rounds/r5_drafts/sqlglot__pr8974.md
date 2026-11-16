Teradata: support the `(TITLE 'heading')` attribute phrase

Teradata lets a display heading be attached to an expression with an attribute phrase written after it, `expr (TITLE 'Display heading')`. The heading only changes how a client labels the column; it is not an alias and does not rename the expression. It can be combined with the `FORMAT` attribute phrase that sqlglot already supports (`x (FORMAT '999')`), either as separate phrases, `x (FORMAT '999') (TITLE 'Heading')`, or in one comma-separated list, `x (TITLE 'Heading', FORMAT '999')`. sqlglot's Teradata dialect currently fails on `SELECT x (TITLE 'Display heading') FROM t` with a `ParseError`.

Expected behaviour (read dialect `teradata`)

1. Parsing and generation. A `(TITLE '<string>')` phrase may follow any expression that may carry a `FORMAT` phrase today: a column, a qualified column, a function call, a parenthesized expression, a literal. The heading must be a string literal; the empty string is allowed. An alias may follow the phrase. These round-trip unchanged in Teradata:
   - `SELECT x (TITLE 'Display heading') FROM t`
   - `SELECT t.x (TITLE '') AS result FROM t`
   - `SELECT COALESCE(x, 1) (TITLE 'Heading') FROM t`
   - `SELECT (x + 1) (TITLE 'Heading') FROM t`

2. Combination with `FORMAT`. One parenthesized list may hold `FORMAT '<string>'` and `TITLE '<string>'` in either order, separated by a comma. Such a list is normalised to two separate phrases, `FORMAT` first: both `SELECT x (TITLE 'Heading', FORMAT '999') FROM t` and `SELECT x (FORMAT '999', TITLE 'Heading') FROM t` are generated as `SELECT x (FORMAT '999') (TITLE 'Heading') FROM t`, and the parsed tree equals the tree of that generated statement. Phrases that are written separately keep their written order.

3. Not an alias. The node that represents an expression with a `TITLE` phrase, and also the existing `exp.FormatPhrase` node, report the `output_name` and `name` of the expression they wrap: for `SELECT x (TITLE 'Not an alias') FROM t` and for `SELECT x (FORMAT '999', TITLE 'Heading') FROM t` the projection's `output_name` is `"x"`. The wrapped expression stays a normal child, so the only `exp.Column` in the first projection is `x`.

4. Optimizer. Both attribute phrases are transparent for type annotation: the annotated type is the type of the wrapped expression, so after `annotate_types` the projection of `SELECT 1 (FORMAT '999', TITLE 'Heading')` is of type `INT`. Lineage sees through the phrase: `lineage("result", "SELECT x (TITLE 'Heading') AS result FROM t", schema={"t": {"x": "INT"}}, dialect="teradata").downstream[0].name` is `"t.x"`.

5. Other dialects have no equivalent. Generating a `TITLE` phrase for a non-Teradata dialect is unsupported: the heading is dropped and only the wrapped expression is written (`SELECT x FROM t` for Postgres); with `unsupported_level=ErrorLevel.RAISE` an `UnsupportedError` is raised.

6. Invalid phrases raise `ParseError` (with `error_level=ErrorLevel.RAISE`): a missing heading `SELECT x (TITLE)`, a heading that is not a string literal (`SELECT x (TITLE heading)`, `SELECT x (TITLE :heading)`), the same attribute twice in one list (`SELECT x (TITLE 'a', TITLE 'b')`), and a trailing comma (`SELECT x (TITLE 'a',)`).

7. Function calls are not affected: `SELECT example_udf("TITLE")` -> `SELECT EXAMPLE_UDF("TITLE")`.

Interface contract (checked by the tests)

- No `exp.Anonymous` node is produced for any of the valid forms above.
- The phrase is represented by an expression node that survives serialization: `exp.Expr.load(expression.dump()) == expression` for every valid statement above.
- `output_name` of the `TITLE` node and of `exp.FormatPhrase` is the wrapped expression's `output_name` (item 3).
- The tests do not assert the name of the new expression class. The reference solution names it `exp.TeradataTitle` with the arguments `this` (the wrapped expression) and `title` (the string literal), and for a combined list nests `exp.FormatPhrase` inside it.
