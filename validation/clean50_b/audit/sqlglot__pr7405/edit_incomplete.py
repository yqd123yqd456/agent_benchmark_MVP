p="sqlglot/optimizer/simplify.py"; s=open(p).read()
old="""            r_const = _is_constant(r)
"""
new="""            r_const = _is_constant(r) or (isinstance(r, exp.Neg) and r.this.is_number)
"""
assert s.count(old)==1; open(p,"w").write(s.replace(old,new))
