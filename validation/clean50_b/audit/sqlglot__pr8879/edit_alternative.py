p = "sqlglot/expressions/core.py"
s = open(p).read()
old = """        return self.is_number and isinstance(self.to_py(), int)
"""
new = """        # Decide from the literal text itself instead of materializing a Python value,
        # so that unconvertible number text simply is not an integer.
        node: Expr = self
        while isinstance(node, Neg):
            node = node.this

        if not isinstance(node, Literal) or node.args.get("is_string"):
            return False

        text = node.this
        if not isinstance(text, str):
            return isinstance(text, int) and not isinstance(text, bool)

        text = text.strip()
        if text[:1] in ("+", "-"):
            text = text[1:]

        digits = text.replace("_", "")
        return (
            digits.isdecimal()
            and not text.startswith("_")
            and not text.endswith("_")
            and "__" not in text
        )
"""
assert old in s
open(p, "w").write(s.replace(old, new))
