Executor: `INTERSECT ALL` and `EXCEPT ALL` lose duplicate rows

The Python executor (`sqlglot.executor.execute`) evaluates `INTERSECT ALL` and `EXCEPT ALL` as if `ALL` were not there: both inputs are reduced to sets, so duplicates disappear.

```python
from sqlglot.executor import execute

tables = {"x": [{"v": 1}, {"v": 1}, {"v": 1}], "y": [{"v": 1}, {"v": 1}]}
execute("SELECT v FROM x INTERSECT ALL SELECT v FROM y", tables=tables).rows
# actual: [(1,)]      expected: [(1,), (1,)]
execute("SELECT v FROM x EXCEPT ALL SELECT v FROM y", tables=tables).rows
# actual: []          expected: [(1,)]
```

Expected behaviour (standard SQL multiset semantics)

- `INTERSECT ALL`: a row that occurs `m` times in the left input and `n` times in the right input occurs `min(m, n)` times in the result.
- `EXCEPT ALL`: such a row occurs `max(m - n, 0)` times in the result. Rows of the left input that do not occur in the right input are all kept; rows that occur only in the right input never appear.
- `INTERSECT` and `EXCEPT` without `ALL` (the `DISTINCT` forms) keep returning each qualifying row once.
- Row order: for all four forms the result follows the order of the left input. For the `ALL` forms each right-side occurrence cancels (`EXCEPT ALL`) or matches (`INTERSECT ALL`) the earliest not yet consumed occurrence of the same row on the left; for the `DISTINCT` forms a row appears at the position of its first occurrence in the left input. For example, with left rows `2, 1, 1, 3, 1` and right rows `1, 3, 3`, `EXCEPT ALL` returns `[(2,), (1,), (1,)]`.
- `UNION` and `UNION ALL` are unchanged.
