Snowflake: support `UPDATE ALL BY NAME` and `INSERT ALL BY NAME` in `MERGE`

Snowflake's `MERGE` can update or insert all columns, matched by column name:

```sql
MERGE INTO t USING s ON t.id = s.id
WHEN MATCHED THEN UPDATE ALL BY NAME
WHEN NOT MATCHED THEN INSERT ALL BY NAME
```

The Snowflake dialect cannot parse these two actions. They are Snowflake's spelling of the "all columns" actions that sqlglot already supports as `UPDATE *` / `INSERT *` (default dialect) and `UPDATE SET *` / `INSERT *` (Databricks).

Expected behaviour

- With `read="snowflake"`, `UPDATE ALL BY NAME` and `INSERT ALL BY NAME` are accepted as the action of a `WHEN [NOT] MATCHED [AND <condition>] THEN` clause and mean the same as the star forms.
- With `write="snowflake"`, an update-all or insert-all action of a `MERGE` is written as `UPDATE ALL BY NAME` / `INSERT ALL BY NAME` instead of with a star, regardless of the dialect it was read from.
- Other dialects keep their star syntax, also when the statement was read from Snowflake.

Examples

- Snowflake round-trip: `MERGE INTO t USING s ON t.id = s.id WHEN MATCHED THEN UPDATE ALL BY NAME WHEN NOT MATCHED THEN INSERT ALL BY NAME`
- Snowflake to Databricks: the statement above -> `MERGE INTO t USING s ON t.id = s.id WHEN MATCHED THEN UPDATE SET * WHEN NOT MATCHED THEN INSERT *`
- Databricks `MERGE INTO t USING s ON t.id = s.id WHEN MATCHED THEN UPDATE SET * WHEN NOT MATCHED THEN INSERT *` and default-dialect `MERGE INTO t USING s ON t.id = s.id WHEN MATCHED THEN UPDATE * WHEN NOT MATCHED THEN INSERT *` -> Snowflake `MERGE INTO t USING s ON t.id = s.id WHEN MATCHED THEN UPDATE ALL BY NAME WHEN NOT MATCHED THEN INSERT ALL BY NAME`

The new actions can be combined with conditions and with the ordinary actions. These round-trip in Snowflake:

- `MERGE INTO t USING s ON t.id = s.id WHEN MATCHED AND s.value > 0 THEN UPDATE ALL BY NAME WHEN MATCHED THEN DELETE WHEN NOT MATCHED AND s.value > 0 THEN INSERT ALL BY NAME`
- `MERGE INTO t USING s ON t.id = s.id WHEN MATCHED THEN UPDATE ALL BY NAME WHEN NOT MATCHED THEN INSERT (id, value) VALUES (s.id, s.value)`
- `MERGE INTO t USING s ON t.id = s.id WHEN MATCHED THEN UPDATE SET value = s.value WHEN NOT MATCHED THEN INSERT ALL BY NAME`

Existing `MERGE` behaviour of all dialects (explicit `UPDATE SET ...`, `INSERT (...) VALUES (...)`, `DELETE`, star forms outside Snowflake) must not change.
