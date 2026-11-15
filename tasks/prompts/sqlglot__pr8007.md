`UPDATE character SET x = 1` fails to parse because `CHARACTER SET` is tokenized as one keyword

The tokenizer merges the two words `CHARACTER SET` into a single keyword token. This breaks valid statements in which `character` is an ordinary identifier followed by the `SET` keyword, for example a table named `character`:

```python
import sqlglot
sqlglot.parse_one("UPDATE character SET x = 1", read="postgres").sql(dialect="postgres")
# expected: 'UPDATE character SET x = 1'
```

Fix this so that `character` followed by `SET` is no longer treated as a single token, while real `CHARACTER SET` clauses keep working. In particular these MySQL statements must round-trip unchanged (read and write dialect `mysql`):

- `CREATE DATABASE db CHARACTER SET=utf8`
- `CREATE DATABASE db DEFAULT CHARACTER SET=utf8`
- `CREATE SCHEMA db DEFAULT CHARACTER SET=utf8`

All other existing uses of `CHARACTER SET` (column definitions, `CONVERT ... USING`, table options, etc.) across dialects must continue to parse and generate as before.
