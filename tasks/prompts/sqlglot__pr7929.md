MySQL: `INSERT ... SET ...` is not supported

MySQL has an alternative `INSERT` form that lists the values as assignments:

```
INSERT [INTO] tbl_name SET col = value [, col = value] ... [AS row_alias] [ON DUPLICATE KEY UPDATE assignment_list]
```

sqlglot cannot read it:

```python
>>> sqlglot.parse_one("INSERT INTO `test_table` SET `test_col_1` = 123, `test_col_2` = '456'", dialect="mysql")
sqlglot.errors.ParseError: Invalid expression / Unexpected token. Line 1, Col: 28.
```

Expected behaviour

MySQL documents this form as equivalent to the column-list form, so it is normalized while parsing: the statement is represented, and therefore generated, as a regular `INSERT INTO <table> (<columns>) VALUES (<values>)` with one row. Columns and values keep the order of the assignments, identifier quoting is preserved, and the values are kept as written (including the `DEFAULT` keyword). Anything that follows the assignment list, such as a row alias and an `ON DUPLICATE KEY UPDATE` clause, is kept after the `VALUES` row exactly as it would be for the column-list form. A table qualifier on an assignment target (`SET t.a = 1`) is dropped, leaving only the column name.

Read and written as MySQL, the output must be exactly:

- ``INSERT INTO `test_table` SET `test_col_1` = 123, `test_col_2` = '456'`` -> ``INSERT INTO `test_table` (`test_col_1`, `test_col_2`) VALUES (123, '456')``

Existing `INSERT` forms must keep working unchanged.
