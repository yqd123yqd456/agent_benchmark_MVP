p="sqlglot/executor/python.py"; s=open(p).read()
old="""        if issubclass(step.op, exp.Intersect):
            sink.rows = list(set(left.rows).intersection(set(right.rows)))
        elif issubclass(step.op, exp.Except):
            sink.rows = list(set(left.rows).difference(set(right.rows)))
"""
new="""        if issubclass(step.op, (exp.Intersect, exp.Except)) and not step.distinct:
            # multiset semantics: count how often each left row is matched by the right side
            matched = {row: 0 for row in left.rows}
            for row in right.rows:
                matched[row] += 1

            keep_matched = issubclass(step.op, exp.Intersect)
            for row in left.rows:
                if matched[row] > 0:
                    matched[row] -= 1
                    if keep_matched:
                        sink.append(row)
                elif not keep_matched:
                    sink.append(row)
        elif issubclass(step.op, exp.Intersect):
            right_rows = set(right.rows)
            sink.rows = [row for row in dict.fromkeys(left.rows) if row in right_rows]
        elif issubclass(step.op, exp.Except):
            right_rows = set(right.rows)
            sink.rows = [row for row in dict.fromkeys(left.rows) if row not in right_rows]
"""
assert s.count(old)==1; open(p,"w").write(s.replace(old,new))
