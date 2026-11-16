import ast, json
ex = json.load(open("/tmp/examples.json"))
ok = bugok = bugn = 0
for i, e in enumerate(ex):
    tree = ast.parse(e["code"])
    last = tree.body.pop()
    ns = {}
    try:
        exec(compile(tree, "<ex>", "exec"), ns)
        val = eval(compile(ast.Expression(last.value), "<ex>", "eval"), ns)
        got = val if isinstance(val, str) else repr(val)
    except Exception as err:
        got = "EXC %s: %s" % (type(err).__name__, err)
    good = got == e["expected"]
    bug = not e.get("holds_on_base")
    ok += good; bugn += bug; bugok += good and bug
    print(i, "BUG " if bug else "KEEP", "PASS" if good else "FAIL", "got=%r expected=%r" % (got, e["expected"]))
print("total %d/%d, bug examples %d/%d" % (ok, len(ex), bugok, bugn))
