Teradata: support the `(NAMED alias)` attribute phrase

Teradata lets a name be given to an expression with an attribute phrase written after it, `expr (NAMED name)`, as an alternative to `expr AS name`. It can be combined with the `TITLE` and `FORMAT` attribute phrases that sqlglot already supports, either as separate phrases, `x (NAMED result) (TITLE 'Heading')`, or in one comma-separated list, `x (NAMED result, TITLE 'Heading')`. sqlglot's Teradata dialect currently misreads `x (NAMED result)` as a function call.

Expected behaviour (read dialect `teradata`)

1. Projection alias. When the phrase is attached to a whole select-list item, it is an alias and is generated as `AS`, in Teradata and in other dialects:
   - `SELECT x (NAMED result) FROM t` -> `SELECT x AS result FROM t`
   - `SELECT (x + 1) (NAMED result) FROM t` -> `SELECT (x + 1) AS result FROM t`
   - the name may be an identifier, a quoted identifier, or a string literal, which becomes a quoted identifier: `SELECT x (NAMED 'result name') FROM t` -> `SELECT x AS "result name" FROM t`

   The parsed tree is the same as for the `AS` form: the projection is an `exp.Alias` (its `output_name` is the name), and parsing the generated SQL gives an equal tree. `NAMED` may come in any position relative to `TITLE` and `FORMAT`, as separate phrases or inside one list; the other attributes stay attached to the expression. For example `SELECT x (NAMED result, TITLE 'Heading', FORMAT '999') FROM t` is generated as `SELECT x (FORMAT '999') (TITLE 'Heading') AS result FROM t`. Since the result is an ordinary alias, it works with the optimizer and lineage like one (for `SELECT x (NAMED result) FROM t WHERE result > 1`, qualification resolves `result` in `WHERE` to `t.x`; `lineage("result", ...)` leads to `t.x`; type annotation gives the type of `x`).

2. An explicit alias wins. If the item also has an `AS alias` or a bare alias, that alias is used and the `NAMED` phrase is dropped; other attribute phrases keep their written order, and a comment inside the dropped phrase stays with the expression:
   - `SELECT x (NAMED result) AS a FROM t` and `SELECT x (NAMED result) a FROM t` -> `SELECT x AS a FROM t`
   - `SELECT x (FORMAT '999') (NAMED result) (TITLE 'Heading') AS a FROM t` -> `SELECT x (FORMAT '999') (TITLE 'Heading') AS a FROM t`
   - `SELECT x (NAMED result /* note */) AS a FROM t` -> `SELECT x /* note */ AS a FROM t`

3. Anywhere else (in `WHERE`, as an operand of a larger expression, as a function argument) the phrase cannot be turned into an alias. It is kept as written and round-trips in Teradata: `SELECT x FROM t WHERE x (NAMED result) > 1`, `SELECT x (NAMED inner_result) + 1 AS result FROM t`, `SELECT COALESCE(x (NAMED inner_result), 0) AS result FROM t`. Generating such a statement for another dialect is unsupported: with `unsupported_level=ErrorLevel.RAISE` an `UnsupportedError` is raised.

4. Invalid phrases raise `ParseError` (with `error_level=ErrorLevel.RAISE`): a missing name `(NAMED)`, a name that is not an identifier or string (`(NAMED 123)`, `(NAMED :alias)`), more than one `NAMED` in a list, a trailing comma `(NAMED result,)`, and a list item that is not an attribute keyword (`(NAMED result, 'TITLE' 'Heading')`).

5. Function calls are not affected: `SELECT example_udf("NAMED")` -> `SELECT EXAMPLE_UDF("NAMED")` and `SELECT example_udf(NAMED(x))` -> `SELECT EXAMPLE_UDF(NAMED(x))`.

Interface contract (checked by the tests)

- No `exp.Anonymous` node is produced for any of the valid forms above.
- In case 1 and case 2 the projection node is exactly an `exp.Alias` and the tree contains no `exp.TeradataNamed` node.
- In case 3 the phrase is represented by a node of a new expression class named `exp.TeradataNamed`.
- All resulting trees survive serialization: `exp.Expr.load(expression.dump()) == expression`.
