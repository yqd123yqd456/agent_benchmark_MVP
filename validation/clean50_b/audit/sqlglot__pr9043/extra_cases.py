# ad-hoc checks used while building the patches (rules stated in the prompt)
from sqlglot import parse_one
from sqlglot.optimizer.qualify import qualify
from sqlglot.optimizer import optimize

V = "(VALUES (1, 10, {'k': 10}), (2, 20, {'k': 99})) AS t(id, k, s)"
cases = [
    (f"SELECT s.k FROM {V} ANTI JOIN (VALUES (20)) AS s(k) ON t.k = s.k JOIN (VALUES (10)) AS u(k) ON s.k = u.k", None),
    (f"SELECT s.k FROM {V} JOIN (VALUES (99)) AS u(k) ON s.k = u.k SEMI JOIN (VALUES (20)) AS s(k) ON t.k = s.k", None),
    ("SELECT t.k FROM (VALUES (20, {'k': 99})) AS t(k, s) SEMI JOIN (VALUES ({'k': 20})) AS s(payload) ON t.k = s.payload.k CROSS JOIN (VALUES (1)) AS payload(v)", None),
    ("SELECT s.k, u.k FROM (VALUES (20, {'k': 99}, {'k': 88})) AS t(k, s, u) SEMI JOIN (VALUES (20)) AS s(k) ON t.k = s.k AND s.k = 20 ANTI JOIN (VALUES (20)) AS u(k) ON t.k = u.k AND s.k = 20", None),
    (f"SELECT t.id FROM {V} SEMI JOIN (VALUES (1)) AS s(v) ON t.k = s.k", None),
    ("SELECT t.id FROM (VALUES (1, 10, {'payload': {'k': 10}})) AS t(id, k, s) ANTI JOIN (VALUES (1)) AS s(v) ON t.k = s.payload.k", None),
]
schema = {"t1": {"id": "INT", "k": "INT", "s": "STRUCT(k INT)"}, "t2": {"k": "INT", "payload": "STRUCT(k INT, nested STRUCT(k INT))"}}
schema2 = {"t1": {"id": "INT", "k": "INT", "s": "STRUCT(v INT)"}, "t2": {"k": "INT"}}
for kind in ("SEMI", "ANTI"):
    for prefix, source in (("", "t2 AS s"), ("", "(SELECT DISTINCT * FROM t2) AS s"), ("WITH s AS (SELECT * FROM t2) ", "s")):
        for column in ("s.k", "s.payload.k", "s.payload.nested.k"):
            cases.append((f"{prefix}SELECT t1.id FROM t1 {kind} JOIN {source} ON t1.k = {column}", schema))
    for prefix, source in (("", "t2 AS s(v)"), ("WITH cte AS (SELECT * FROM t2) ", "cte AS s(v)")):
        cases.append((f"{prefix}SELECT t1.id FROM t1 {kind} JOIN {source} ON t1.k = s.v", schema2))
for sql, sch in cases:
    print(sql)
    for f in (qualify, optimize):
        kw = {"quote_identifiers": False} if f is qualify else {}
        try:
            print("  ", f.__name__, "->", f(parse_one(sql, read="duckdb"), schema=sch, dialect="duckdb", **kw).sql("duckdb"))
        except Exception as e:
            print("  ", f.__name__, "-> ERROR", type(e).__name__, e)
