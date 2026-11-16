Postgres: `GENERATE_SERIES` turns numeric string steps into intervals and fails on compound interval steps

Reading Postgres, the third (step) argument of `GENERATE_SERIES` is always forced into a single-value interval. That breaks valid SQL: `GENERATE_SERIES(1, 3, '1')` is written back as `GENERATE_SERIES(1, 3, INTERVAL '1')`, a step such as `'1 month 2 days'` raises an `AssertionError`, and `'00:00:01'` raises a parse error, with or without an `INTERVAL` prefix.

Expected behaviour

Only a string step that is one "simple" interval is normalized: optional surrounding whitespace, an optional sign (whitespace may follow it), a decimal number (`12`, `0.5`, `.5`, `1.`), optional whitespace, then one alphabetic unit word. These keep today's output: `'+1 day'` gives `INTERVAL '1 DAY'` in Postgres, `INTERVAL '1' DAY` in DuckDB, Spark, Databricks and Trino (a leading `+` is dropped, `.5` becomes `0.5`, `1.` becomes `1`).

Every other step is written back to Postgres exactly as given, including its original text and whether it had an `INTERVAL` prefix: unit-less numeric strings (`'1'`, `'-1'`, `'.5'`, `'1e0'`), compound strings (`'1 month 2 days'`), ISO strings (`'P1M2D'`), time strings (`'00:00:01'`), and `INTERVAL '+1'`.

One output change for simple steps: when the normalized number contains a decimal point, DuckDB must get value and unit in one string, e.g. `'.5 seconds'` gives `INTERVAL '0.5 SECONDS'` and `'-0.5 hours'` gives `INTERVAL '-0.5 HOURS'`. Other dialects are unchanged (Spark `INTERVAL '0.5' SECONDS`, Trino `INTERVAL '0.5' SECOND`), as are interval literals outside `GENERATE_SERIES`.
