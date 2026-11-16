BigQuery: `ML.GENERATE_TEXT` / `AI.GENERATE_*` calls whose first argument is `MODEL <name>` fail to parse

BigQuery's generative AI functions take a model reference as first argument, written with the `MODEL` keyword, followed by the input and an optional settings struct:

```sql
SELECT * FROM ML.GENERATE_TEXT(MODEL `mydataset.gemini_model`, TABLE `mydataset.prompt_table`, STRUCT(0.15 AS temperature))
```

SQLGlot already supports this shape for some functions (`ML.PREDICT`, `ML.GENERATE_EMBEDDING`, ...), but for the functions below it raises a `ParseError` at `MODEL`.

Expected behaviour (read and write dialect `bigquery`)

The functions `GENERATE_TEXT`, `GENERATE_TABLE`, `GENERATE_BOOL`, `GENERATE_INT` and `GENERATE_DOUBLE` accept the signature

```
<fn>(MODEL <model name>, <input> [, <settings expression>])
```

- They may be called with the `ML.` or the `AI.` prefix; the prefix is preserved in the output. They may be used as a table source in `FROM` or as a scalar expression in a projection.
- `<model name>` is a (possibly qualified, possibly backtick-quoted) name; quoting is preserved.
- `<input>` is one of: `TABLE <table name>`, a parenthesized query `(SELECT ...)`, or an ordinary scalar expression such as a string literal. On output the keyword `TABLE` is written only in front of a table name: a parenthesized query and a scalar expression are written as they are.
- The third argument is optional and is written back unchanged.

These statements must round-trip unchanged:

- `SELECT * FROM ML.GENERATE_TEXT(MODEL `mydataset.gemini_model`, TABLE `mydataset.prompt_table`, STRUCT(0.15 AS temperature))`
- `SELECT * FROM AI.GENERATE_TEXT(MODEL `mydataset.gemini_model`, TABLE `mydataset.prompt_table`, STRUCT(0.15 AS temperature))`
- `SELECT * FROM AI.GENERATE_TABLE(MODEL `mydataset.gemini_model`, (SELECT 'Q' AS prompt), STRUCT('name STRING' AS output_schema))`
- `SELECT AI.GENERATE_BOOL(MODEL `mydataset.gemini_model`, 'Is sky blue?')`

Must be kept

Existing BigQuery ML/AI calls keep working, for example `SELECT * FROM ML.PREDICT(MODEL mydataset.m, TABLE mydataset.t)`, `SELECT * FROM ML.GENERATE_EMBEDDING(MODEL `mydataset.m`, TABLE `mydataset.t`, STRUCT(TRUE AS flatten_json_output))`, `SELECT ML.DISTANCE(a, b)` and `SELECT AI.GENERATE('Is sky blue?', connection_id => 'x')`.

Interface contract

The tests check only the generated SQL. No expression class or argument name is asserted.
