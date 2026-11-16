p = "sqlglot/optimizer/qualify_columns.py"
s = open(p).read()

old = """        _convert_columns_to_dots(scope, resolver)
        _qualify_columns(
"""
new = """        _convert_columns_to_dots(scope, resolver, _bind_semi_anti_join_columns(scope, resolver))
        _qualify_columns(
"""
assert s.count(old) == 1
s = s.replace(old, new)

old = """def _convert_columns_to_dots(scope: Scope, resolver: Resolver) -> None:
"""
new = '''def _bind_semi_anti_join_columns(scope: Scope, resolver: Resolver) -> set[int]:
    """
    Binds references to a SEMI/ANTI join's right-hand source made in that join's own ON clause.

    The right-hand source of such a join is only visible in its ON clause. There, `<join>.<col>`
    is a column of that source if it exposes `<col>` (or its columns are unknown), even when
    `<join>` is also the name of a (struct) column of another source. Longer paths are rewritten
    to `Dot(<join>.<col>, field, ...)`.

    Returns:
        The ids of the columns that were bound and thus must not be treated as struct lookups.
    """
    bound: set[int] = set()
    rewritten = False

    for join in scope.expression.args.get("joins") or []:
        on = join.args.get("on")
        join_name = join.alias_or_name
        if not on or not join_name or not join.is_semi_or_anti_join:
            continue

        own_columns: set[str] | None = None

        for column in list(on.find_all(exp.Column)):
            if type(column) is not exp.Column:
                continue
            if column.find_ancestor(exp.Join, exp.Select) is not join:
                # Nested queries have their own scope
                continue

            parts = column.parts
            if len(parts) < 2 or parts[0].name != join_name:
                continue

            if own_columns is None:
                own_columns = set(resolver.get_source_columns(join_name))

            field = parts[1]
            if not (
                isinstance(field, exp.Star)
                or not own_columns
                or "*" in own_columns
                or field.name in own_columns
            ):
                # Not a column of the join's source: leave it to the struct field fallback
                continue

            dot_parts = column.meta.pop("dot_parts", [])
            if len(parts) == 2:
                bound.add(id(column))
                continue

            new_column = exp.column(field, table=parts[0])
            if dot_parts:
                new_column.meta["dot_parts"] = dot_parts[2:]

            column.replace(exp.Dot.build([new_column, *parts[2:]]))
            bound.add(id(new_column))
            rewritten = True

    if rewritten:
        scope.clear_cache()

    return bound


def _convert_columns_to_dots(
    scope: Scope, resolver: Resolver, bound_columns: t.Collection[int] = ()
) -> None:
'''
assert s.count(old) == 1
s = s.replace(old, new)

old = """        if isinstance(column, exp.Dot):
            continue

        is_star = isinstance(column.this, exp.Star)
        column_table: str | exp.Identifier | None = column.table
"""
new = """        if isinstance(column, exp.Dot) or id(column) in bound_columns:
            continue

        is_star = isinstance(column.this, exp.Star)
        column_table: str | exp.Identifier | None = column.table
"""
assert s.count(old) == 1
s = s.replace(old, new)
open(p, "w").write(s)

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
