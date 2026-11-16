Trino: support `LOOP`, `REPEAT`, `ITERATE` and `LEAVE` statements in SQL routine bodies

Trino inline functions (`WITH FUNCTION name(args) RETURNS type BEGIN ... END SELECT ...`) have a procedural body. SQLGlot's Trino dialect already handles `DECLARE`, `SET`, `RETURN`, `IF ... END IF`, `CASE`, nested `BEGIN ... END` and `[label:] WHILE cond DO ... END WHILE` in such a body. The remaining control statements raise a `ParseError`:

- `[label:] LOOP <statements> END LOOP` (https://trino.io/docs/current/udf/sql/loop.html)
- `[label:] REPEAT <statements> UNTIL <condition> END REPEAT` (https://trino.io/docs/current/udf/sql/repeat.html)
- `ITERATE <label>` (https://trino.io/docs/current/udf/sql/iterate.html)
- `LEAVE <label>` (https://trino.io/docs/current/udf/sql/leave.html)

Expected behaviour (read and write dialect `trino`)

These statements are accepted wherever a routine statement is accepted (directly in the body, inside `IF`, inside `WHILE`, inside each other) and are generated in the same form as the statements that are already supported:

- statements of a body are separated by `; ` and every statement of a loop body ends with `;`, so the output is `LOOP stmt1; stmt2; END LOOP` and `REPEAT stmt1; stmt2; UNTIL <condition> END REPEAT` (no `;` between the condition and `END REPEAT`);
- an optional label is written as `label: ` in front of `LOOP` / `REPEAT`, as for `WHILE`;
- `ITERATE label` and `LEAVE label` are written as they are;
- a `LOOP` or `REPEAT` block may be the last statement of the function body (no `RETURN` after it); the parser does not check that a function ends with `RETURN`;
- `iterate` and `leave` are valid label names: in `iterate: LOOP ... LEAVE iterate; ... END LOOP` and `leave: LOOP ... LEAVE leave; ... END LOOP` the first word is a label, not the start of an `ITERATE` / `LEAVE` statement.

These statements must round-trip unchanged (the function name in the final `SELECT` is upper-cased by SQLGlot, as today):

- `WITH FUNCTION test_repeat(a BIGINT) RETURNS BIGINT BEGIN REPEAT SET a = a + 1; UNTIL a >= 10 END REPEAT; RETURN a; END SELECT TEST_REPEAT(5)`
- `WITH FUNCTION f(n BIGINT) RETURNS BIGINT BEGIN DECLARE i BIGINT DEFAULT 0; abc: LOOP IF i >= n THEN LEAVE abc; END IF; SET i = i + 1; END LOOP; RETURN i; END SELECT F(5)`
- `WITH FUNCTION iter_count() RETURNS BIGINT BEGIN DECLARE a BIGINT DEFAULT 0; DECLARE b BIGINT DEFAULT 0; top: REPEAT SET a = a + 1; IF a <= 3 THEN ITERATE top; END IF; SET b = b + 1; UNTIL a >= 10 END REPEAT; RETURN b; END SELECT ITER_COUNT()`
- `WITH FUNCTION nested_test(n BIGINT) RETURNS BIGINT BEGIN DECLARE total BIGINT DEFAULT 0; DECLARE i BIGINT DEFAULT 0; DECLARE j BIGINT DEFAULT 0; outer_loop: WHILE i < n DO SET j = 0; inner_loop: LOOP IF j >= 3 THEN LEAVE inner_loop; END IF; SET total = total + 1; SET j = j + 1; END LOOP; SET i = i + 1; END WHILE; RETURN total; END SELECT NESTED_TEST(2)`
- `WITH FUNCTION last_stmt(n BIGINT) RETURNS BIGINT BEGIN DECLARE i BIGINT DEFAULT 0; top: LOOP IF i >= n THEN LEAVE top; END IF; SET i = i + 1; END LOOP; END SELECT LAST_STMT(5)`
- `WITH FUNCTION label_test(n BIGINT) RETURNS BIGINT BEGIN DECLARE i BIGINT DEFAULT 0; iterate: LOOP IF i >= n THEN LEAVE iterate; END IF; SET i = i + 1; END LOOP; RETURN i; END SELECT LABEL_TEST(5)`

Must be kept

The routine statements that already work keep working, for example `WITH FUNCTION w(n BIGINT) RETURNS BIGINT BEGIN DECLARE i BIGINT DEFAULT 0; top: WHILE i < n DO SET i = i + 1; END WHILE; RETURN i; END SELECT W(3)` round-trips unchanged.

Interface contract

The tests check only the generated Trino SQL. No expression class or argument name is asserted.
