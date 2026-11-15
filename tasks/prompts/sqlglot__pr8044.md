Trino: support `IF ... THEN ... [ELSEIF ...] [ELSE ...] END IF` statements in inline SQL routines

sqlglot's Trino dialect parses inline SQL functions (`WITH FUNCTION ... RETURNS ... BEGIN ... END SELECT ...`) whose body contains `DECLARE`, `SET` and `RETURN` statements, but not the `IF` statement (https://trino.io/docs/current/udf/sql/if.html):

```
IF condition THEN statements
  [ ELSEIF condition THEN statements ] ...
  [ ELSE statements ]
END IF
```

Expected behaviour (read and write dialect `trino`): routine bodies that contain `IF` statements round-trip unchanged, for example

```
WITH FUNCTION simple_if(a BIGINT) RETURNS VARCHAR BEGIN IF a = 0 THEN RETURN 'zero'; ELSEIF a = 1 THEN RETURN 'one'; ELSE RETURN 'more than one or negative'; END IF; END SELECT SIMPLE_IF(3)
```

This includes an `IF` without `ELSEIF`/`ELSE`, an `ELSEIF` chain without a final `ELSE`, nested `IF` statements, several statements per branch, statements before and after the `IF` (such as `DECLARE`, `SET` and a trailing `RETURN`), and a `CASE` expression inside a branch, whose own `ELSE`/`END` must not be confused with those of the surrounding `IF`.
