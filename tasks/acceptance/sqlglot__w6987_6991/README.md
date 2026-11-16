# Supplementary acceptance tests: sqlglot__w6987_6991

Reason: The upstream tests of PRs 6987 and 6988 only round-trip SELECT VERSION(), which already passes on the start state; the prompt additionally requires parsing to exp.CurrentVersion and the cross-dialect spelling.

These tests are added to the hidden tests only (never to the agent image). Every assertion
re-runs an example that the task prompt quotes and compares it with the output the prompt states.

| Part | Example | Stated output | Result on start state | Result with reference |
|---|---|---|---|---|
| 1 | `type(sqlglot.parse_one("SELECT VERSION()", read="postgres").selects[0]).__name__` | `CurrentVersion` | `Anonymous` | `CurrentVersion` |
| 1 | `sqlglot.transpile("SELECT VERSION()", read="redshift", write="snowflake")[0]` | `SELECT CURRENT_VERSION()` | `SELECT VERSION()` | `SELECT CURRENT_VERSION()` |
| 2 | `type(e.selects[0]).__name__ + " \| " + e.sql(dialect="trino")` | `CurrentVersion | SELECT VERSION()` | `Anonymous | SELECT VERSION()` | `CurrentVersion | SELECT VERSION()` |
