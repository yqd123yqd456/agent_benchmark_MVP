p="sqlglot/executor/python.py"; s=open(p).read()
old="""        if issubclass(step.op, exp.Intersect):
            sink.rows = list(set(left.rows).intersection(set(right.rows)))
        elif issubclass(step.op, exp.Except):
            sink.rows = list(set(left.rows).difference(set(right.rows)))
"""
new="""        if issubclass(step.op, (exp.Intersect, exp.Except)):
            # Tag every row with its occurrence number so that multisets become plain sets:
            # the k-th occurrence of a row on the left pairs with the k-th one on the right.
            def numbered(rows):
                occurrence = collections.defaultdict(itertools.count)
                return [(row, next(occurrence[row])) for row in rows]

            right_tagged = set(numbered(right.rows))
            in_right = issubclass(step.op, exp.Intersect)

            for row, k in numbered(left.rows):
                if step.distinct:
                    if k == 0 and ((row, 0) in right_tagged) is in_right:
                        sink.append(row)
                elif ((row, k) in right_tagged) is in_right:
                    sink.append(row)
"""
assert s.count(old)==1; open(p,"w").write(s.replace(old,new))
