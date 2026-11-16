Trino: support the `CASE` statement in SQL routine bodies (inline `WITH FUNCTION`)

The Trino dialect parses inline SQL routines (`WITH FUNCTION name(args) RETURNS type BEGIN ... END SELECT ...`) with the statements `DECLARE`, `SET`, `RETURN`, `IF ... END IF` and nested `BEGIN ... END`. The routine `CASE` statement (https://trino.io/docs/current/udf/sql/case.html) is missing: a body that contains one raises `ParseError: Expected routine statement`.

Syntax to support (read and write dialect `trino`)

```
CASE [operand]
  WHEN condition_or_value THEN statement; [statement; ...]
  [WHEN ... THEN statement; ...]
  [ELSE statement; [statement; ...]]
END CASE
```

- Both forms exist: with an operand (`CASE a WHEN 0 THEN ...`) and without (`CASE WHEN a = 0 THEN ...`).
- One or more `WHEN` branches; `ELSE` is optional. Each branch holds one or more routine statements, each terminated by `;`.
- The statement always ends with `END CASE` (a bare `END` is not valid for the statement form) and, like every routine statement, is followed by `;` inside the enclosing block.
- Branch bodies may contain any routine statement, including nested `CASE` statements, `IF ... END IF` and `SET`/`RETURN` whose value is an ordinary `CASE ... END` expression. A `CASE` expression inside a branch must not be confused with the surrounding statement's `ELSE` / `END CASE`.
- The `CASE` statement may be the last statement of the body, directly before the enclosing `END`.

Expected behaviour

Such routines parse without error or warning and are generated back unchanged (single-line form, one space between tokens, as the existing routine statements are generated). These must round-trip exactly:

- `WITH FUNCTION simple_case(a BIGINT) RETURNS VARCHAR BEGIN CASE a WHEN 0 THEN RETURN 'zero'; WHEN 1 THEN RETURN 'one'; ELSE RETURN 'more than one or negative'; END CASE; RETURN NULL; END SELECT SIMPLE_CASE(0)`
- `WITH FUNCTION no_operand_no_else(a INTEGER) RETURNS VARCHAR BEGIN CASE WHEN a = 0 THEN RETURN 'zero'; END CASE; RETURN 'other'; END SELECT NO_OPERAND_NO_ELSE(1)`
- `WITH FUNCTION nested_case(a BIGINT, b BIGINT) RETURNS VARCHAR BEGIN DECLARE result VARCHAR; CASE WHEN a = 0 THEN CASE b WHEN 0 THEN SET result = 'a0b0'; ELSE SET result = 'a0bN'; END CASE; ELSE SET result = 'aN'; END CASE; RETURN result; END SELECT NESTED_CASE(0, 0)`
- `WITH FUNCTION mix(a INTEGER) RETURNS INTEGER BEGIN DECLARE result INTEGER DEFAULT 0; CASE WHEN a > 0 THEN IF a > 10 THEN SET result = 1; ELSE SET result = 2; END IF; ELSE SET result = CASE WHEN a < -10 THEN -1 ELSE -2 END; END CASE; RETURN result; END SELECT MIX(1)`
- `WITH FUNCTION last_stmt(a INTEGER) RETURNS VARCHAR BEGIN CASE a WHEN 0 THEN RETURN 'zero'; ELSE RETURN 'other'; END CASE; END SELECT LAST_STMT(1)`

Existing routine support (`IF`, `DECLARE`, `SET`, `RETURN`, nested blocks) and ordinary `CASE` expressions must keep working unchanged. How the statement is represented in the syntax tree is up to you; the tests only check the Trino round trip.
