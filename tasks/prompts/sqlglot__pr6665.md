BigQuery: column qualification ignores an UNNEST alias that shadows a column of a joined table

In BigQuery, `FROM UNNEST(...) AS name` introduces `name` as a value that can be referenced directly. When another table in the same query has a column with the same name, `sqlglot.optimizer.qualify.qualify` resolves the unqualified reference to that table's column instead of the UNNEST alias.

```python
from sqlglot import parse_one
from sqlglot.optimizer.qualify import qualify

sql = """
SELECT timeline_date
FROM UNNEST(GENERATE_DATE_ARRAY('2020-01-01', '2020-01-03')) AS timeline_date
LEFT JOIN production_tier ON production_tier.timeline_date = timeline_date
"""
schema = {"production_tier": {"timeline_date": "DATE", "id": "INT"}}
print(qualify(parse_one(sql, dialect="bigquery"), schema=schema, dialect="bigquery").sql(dialect="bigquery"))
```

Expected output (one line):

```
SELECT `timeline_date` AS `timeline_date` FROM UNNEST(GENERATE_DATE_ARRAY('2020-01-01', '2020-01-03', INTERVAL '1' DAY)) AS `timeline_date` LEFT JOIN `production_tier` AS `production_tier` ON `production_tier`.`timeline_date` = `timeline_date`
```

That is, the unqualified `timeline_date` references must keep pointing at the UNNEST alias and must not be rewritten to `production_tier.timeline_date`. Existing qualification behaviour for other dialects and queries must not change.
