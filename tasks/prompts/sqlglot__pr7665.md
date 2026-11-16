JSONPath: an unclosed filter or script expression raises `IndexError` instead of `ParseError`

`sqlglot.jsonpath.parse` reports malformed paths with `sqlglot.errors.ParseError`. A path whose filter expression runs off the end of the string is an exception to that: it crashes with a bare `IndexError`.

```python
from sqlglot import jsonpath

jsonpath.parse("$[?(@.x")
# IndexError: list index out of range; expected: ParseError
```

Expected behaviour

- Any path in which a bracketed filter expression (`[?(...`) or script expression (`[(...`) is still open when the path ends raises `ParseError`, like any other unclosed bracket (for example `$[0` already does), whatever the content of the unfinished expression.
- Well-formed paths are unaffected: `$[?(@.x > 1)]` still parses and is generated back as the same path.
