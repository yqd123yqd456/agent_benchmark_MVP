p="sqlglot/optimizer/simplify.py"; s=open(p).read()
old="""def _is_interval("""
new="""def _is_signed_number(expression: exp.Expr) -> bool:
    # a numeric literal preceded by one or more unary minus signs
    node = expression
    while isinstance(node, exp.Neg):
        node = node.this
    return node is not expression and isinstance(node, exp.Literal) and node.is_number


def _is_interval("""
assert s.count(old)==1; s=s.replace(old,new)
old="""                m for m in matching if not _is_constant(m) and not m.find(*self.NONDETERMINISTIC)
"""
new="""                m
                for m in matching
                if not _is_constant(m)
                and not _is_signed_number(m)
                and not m.find(*self.NONDETERMINISTIC)
"""
assert s.count(old)==1; s=s.replace(old,new)
old="""            l_const = _is_constant(l)
            r_const = _is_constant(r)
"""
new="""            l_const = _is_constant(l) or _is_signed_number(l)
            r_const = _is_constant(r) or _is_signed_number(r)
"""
assert s.count(old)==1; s=s.replace(old,new)
open(p,"w").write(s)
