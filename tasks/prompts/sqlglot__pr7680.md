MySQL: `UPDATE` with several tables raises a ParseError

MySQL allows an `UPDATE` statement to name more than one table before `SET`, either as a comma-separated list or with joins. sqlglot only handles a single table there.

This works:

```sql
UPDATE authors SET authors.deleted_at = now()
```

This fails with `ParseError: Invalid expression / Unexpected token`:

```sql
UPDATE authors, books SET authors.deleted_at = now(), books.deleted_at = now()
```

Expected behaviour

With the MySQL dialect, the table part of `UPDATE` may be a comma-separated list of tables, a table followed by joins (`CROSS JOIN`, `LEFT JOIN ... ON ...`, and so on), or a mix of both. Such statements must parse and be generated back in the same form: the tables and joins stay before `SET`, in their original order and with the original join syntax, followed by the assignments and the optional `WHERE`. These two statements must round-trip unchanged, character for character, when read and written as MySQL:

- `UPDATE items, month SET items.price = month.price WHERE items.id = month.id`
- `UPDATE a CROSS JOIN b SET a.x = 1`

The same holds when a table in the comma-separated list is itself followed by a join.

Single-table `UPDATE` statements, and `UPDATE` handling in the other dialects, must keep working as before.
