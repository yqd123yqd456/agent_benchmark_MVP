StarRocks: parse `map{key:value, ...}` literals as maps

StarRocks has a map literal `map{key:value, ...}` (https://docs.starrocks.io/docs/sql-reference/data-types/semi_structured/Map/). The `starrocks` dialect currently parses it as a struct and drops the `map` keyword, so `map{'a':1}['a']` is generated as `STRUCT(1 AS a)['a']`, which StarRocks rejects. Read and write dialect is `starrocks` unless stated otherwise.

Expected behaviour

1. `map{...}` (the word `map` in any letter case, directly followed by `{`) is a map literal, represented the same way as DuckDB's `MAP {...}` literal, and StarRocks generates it as `MAP{k1:v1, k2:v2}`: upper-case `MAP`, no space before `{`, no space after `:`, entries separated by `, `. An empty literal is `MAP{}`.

   - `SELECT MAP{1:1, 2:2, 3:3} AS numbers` round-trips.
   - `SELECT map{true:map{3.13:"abc"}, false:map{}} AS nest` -> `SELECT MAP{TRUE:MAP{3.13:'abc'}, FALSE:MAP{}} AS nest`
   - `SELECT MAP{1:NULL}` round-trips.

2. Subscripts that follow the literal apply to the map, not the other way round: `SELECT MAP{1:2, 3:NULL}[1]` and `SELECT MAP{1:MAP{2:1}, 3:NULL}[1][2]` round-trip.

3. Keys and values are arbitrary expressions. A key that is a column reference stays a column reference, qualified or not:

   - `SELECT MAP{t.k:10}[1] FROM (SELECT 1 AS k) AS t CROSS JOIN (SELECT 2 AS k) AS u` round-trips.
   - `SELECT MAP{k:v}['a'] FROM (SELECT 'a' AS k, 10 AS v) AS t` round-trips and is `SELECT MAP {k: v}['a'] FROM (SELECT 'a' AS k, 10 AS v) AS t` in DuckDB.

   The same holds for DuckDB's own literal: with read and write dialect `duckdb`, `SELECT MAP {t.k: t.v} FROM (SELECT 'a' AS k, 10 AS v) AS t` must round-trip (currently the table qualifier of the key is lost).

4. Transpilation with DuckDB works in both directions: StarRocks `SELECT MAP{'a':1, 'b':2}['a'] AS x` is DuckDB `SELECT MAP {'a': 1, 'b': 2}['a'] AS x`, and DuckDB `SELECT MAP {'a': 1, 'b': 2} AS m` is StarRocks `SELECT MAP{'a':1, 'b':2} AS m`.

5. `map` not followed by `{` is still an ordinary identifier: `SELECT map, t.map, map[1] FROM t` round-trips.

Interface contract (checked by the tests)

- The literal is parsed into an `exp.ToMap` node (the node DuckDB's `MAP {...}` already produces). In `SELECT MAP{1:1, 2:2, 3:3} AS numbers` the aliased expression is the `exp.ToMap`; in `MAP{...}[1]` the `exp.ToMap` is the subscripted operand.
