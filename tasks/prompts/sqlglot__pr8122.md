Trino: parse `WHILE ... DO ... END WHILE` statements in SQL routine bodies

Trino SQL routines (inline functions, `WITH FUNCTION name(...) RETURNS type BEGIN ... END SELECT ...`) are already parsed by the `trino` dialect for `DECLARE`, `SET`, `RETURN`, `IF ... END IF`, `CASE ... END CASE` and nested `BEGIN ... END`. The `WHILE` statement (https://trino.io/docs/current/udf/sql/while.html) is missing:

```
[label :] WHILE condition DO
  statements
END WHILE
```

Any routine body that contains it fails to parse. Read and write dialect is `trino`.

Expected behaviour

1. `WHILE <condition> DO <statement>; [<statement>; ...] END WHILE` is accepted wherever a routine statement is accepted, and is generated back in exactly this single-line form: `WHILE <condition> DO <stmt>; <stmt>; END WHILE` (each body statement followed by `;`, then `END WHILE`; inside the enclosing block the statement itself is followed by `;` like every other statement). This must round-trip unchanged:

   `WITH FUNCTION npow(n BIGINT) RETURNS BIGINT BEGIN DECLARE r BIGINT DEFAULT 1; DECLARE p BIGINT DEFAULT n; WHILE p > 1 DO SET r = r * n; SET p = p - 1; END WHILE; RETURN r; END SELECT NPOW(5)`

2. An optional label, `identifier:` directly before `WHILE`, is kept and generated as `label: WHILE ...`:

   `WITH FUNCTION npow_labeled(n BIGINT) RETURNS BIGINT BEGIN DECLARE r BIGINT DEFAULT 1; DECLARE p BIGINT DEFAULT n; abc: WHILE p > 1 DO SET r = r * n; SET p = p - 1; END WHILE; RETURN r; END SELECT NPOW_LABELED(5)`

3. The loop may be the last statement of the enclosing block:

   `WITH FUNCTION last_stmt(n BIGINT) RETURNS BIGINT BEGIN DECLARE r BIGINT DEFAULT 1; WHILE r < n DO SET r = r + 1; END WHILE; END SELECT LAST_STMT(5)`

4. The body takes every routine statement, including `IF ... END IF`, `CASE ... END CASE` and nested `WHILE`; these round-trip:

   - `WITH FUNCTION count_evens(n BIGINT) RETURNS BIGINT BEGIN DECLARE total BIGINT DEFAULT 0; DECLARE i BIGINT DEFAULT 0; WHILE i < n DO SET total = total + 1; IF i = 0 THEN SET total = total + 1; END IF; SET i = i + 1; END WHILE; RETURN total; END SELECT COUNT_EVENS(3)`
   - `WITH FUNCTION while_case(n BIGINT) RETURNS BIGINT BEGIN DECLARE i BIGINT DEFAULT 0; WHILE i < n DO CASE WHEN i = 0 THEN SET i = 1; ELSE SET i = i + 1; END CASE; END WHILE; RETURN i; END SELECT WHILE_CASE(3)`

5. Existing routine parsing and the T-SQL `WHILE ... BEGIN ... END` statement must keep working.

The tests check SQL strings only. (The upstream implementation represents the loop with the existing `exp.WhileBlock` node and an additional optional `label` argument; this is a suggestion, not a requirement.)
