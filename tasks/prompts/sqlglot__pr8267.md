SQLite: `RANGE` window frames starting at `CURRENT ROW` silently lose their end bound

When generating SQLite SQL, sqlglot shortens every `RANGE` frame that starts at `CURRENT ROW` to the short form `RANGE CURRENT ROW`, even if the frame has an explicit end bound. In SQLite an omitted end bound means "ends at the current row", so the generated query silently returns different results:

```python
import sqlglot
sql = "SELECT id, SUM(amt) OVER (ORDER BY id RANGE BETWEEN CURRENT ROW AND UNBOUNDED FOLLOWING) AS remaining FROM t"
sqlglot.transpile(sql, read="sqlite", write="sqlite")[0]
# actual:   SELECT id, SUM(amt) OVER (ORDER BY id RANGE CURRENT ROW) AS remaining FROM t
# expected: identical to the input
```

The same happens when writing SQLite from another dialect.

Expected behaviour

A `RANGE` frame that starts at `CURRENT ROW` and has an explicit end bound keeps the full `RANGE BETWEEN CURRENT ROW AND <end>` form in SQLite output. This is true for every kind of end bound: `UNBOUNDED FOLLOWING`, an offset expression followed by `FOLLOWING` (for example `1 FOLLOWING`), and also an explicitly written `CURRENT ROW` (`RANGE BETWEEN CURRENT ROW AND CURRENT ROW` is not shortened). Such statements must round-trip through SQLite exactly as written.

Unchanged behaviour

- The short form `RANGE CURRENT ROW`, written without an end bound, still round-trips as `RANGE CURRENT ROW`.
- `ROWS` frames and `RANGE` frames with other start bounds are generated as before.
