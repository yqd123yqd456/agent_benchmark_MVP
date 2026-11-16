Expressions: add `pipe` and `apply` methods for fluent chaining of user functions

Expression objects are built with chained method calls (`select(...).from_(...).where(...)`). There is no way to insert a user-defined function into such a chain without breaking it up. Add two methods, available on every expression object (all node types: columns, selects, literals, ...), in the style of the equally named helpers of data-frame libraries.

Interface contract (checked by the tests)

- `expr.pipe(func, *args, **kwargs)` calls `func(expr, *args, **kwargs)` and returns whatever `func` returns (which need not be an expression). The expression is passed as the first positional argument, the remaining positional and keyword arguments are forwarded unchanged.

- `expr.apply(func, *args, **kwargs)` calls `func(expr, *args, **kwargs)` for its side effects, ignores the return value, and returns `expr` itself (the same object, not a copy).

Neither method copies or otherwise modifies the expression; exceptions raised by `func` propagate.

Example

```python
from sqlglot import exp

def add_val(expr, val, *, squared):
    return expr + (val**2 if squared else val)

col = exp.column("age")
col.pipe(add_val, 5, squared=True).sql()          # 'age + 25'
col.pipe(lambda e: add_val(e, 5, squared=True))   # same result
col.apply(lambda e: None) is col                  # True
col.apply(print).pipe(add_val, 1, squared=False).sql()   # prints the column, returns 'age + 1'
```

Both methods need docstrings and type annotations consistent with the rest of the class (the return type of `pipe` is the return type of `func`; `apply` returns the type of the instance).
