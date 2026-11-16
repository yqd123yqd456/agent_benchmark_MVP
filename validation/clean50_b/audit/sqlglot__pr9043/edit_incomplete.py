p = "sqlglot/optimizer/qualify_columns.py"
s = open(p).read()
old = """        is_star = isinstance(column.this, exp.Star)
        column_table: str | exp.Identifier | None = column.table
        dot_parts = column.meta.pop("dot_parts", [])
"""
new = """        is_star = isinstance(column.this, exp.Star)
        column_table: str | exp.Identifier | None = column.table
        dot_parts = column.meta.pop("dot_parts", [])

        # Inside a SEMI/ANTI join's own ON clause, a path that starts with the join's
        # alias refers to the join's right-hand source, not to a struct column.
        own_join = column.find_ancestor(exp.Join, exp.Select)
        if (
            column_table
            and isinstance(own_join, exp.Join)
            and own_join.is_semi_or_anti_join
            and column.parts[0].name == own_join.alias_or_name
        ):
            if column.db:
                join_alias, join_column, *fields = column.parts
                column.replace(
                    exp.Dot.build([exp.column(join_column, table=join_alias), *fields])
                )
                converted = True
            continue
"""
assert s.count(old) == 1
open(p, "w").write(s.replace(old, new))

# The resolver only applied column alias lists (`t AS s(a, b)`) for selected sources. The
# right-hand side of a SEMI/ANTI join is not a selected source, so find its alias on the join.
p = "sqlglot/optimizer/resolver.py"
s = open(p).read()
old = """            node, _ = self.scope.selected_sources.get(name) or (None, None)
            if isinstance(node, Scope):
"""
new = """            node, _ = self.scope.selected_sources.get(name) or (None, None)
            if node is None:
                node = next(
                    (
                        join.this
                        for join in self.scope.expression.args.get("joins") or []
                        if join.is_semi_or_anti_join and join.alias_or_name == name
                    ),
                    None,
                )

            if isinstance(node, Scope):
"""
assert s.count(old) == 1
open(p, "w").write(s.replace(old, new))
