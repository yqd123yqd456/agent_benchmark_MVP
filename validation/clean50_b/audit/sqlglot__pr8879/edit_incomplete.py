p = "sqlglot/expressions/core.py"
s = open(p).read()
old = """        return self.is_number and isinstance(self.to_py(), int)
"""
new = """        if not self.is_number:
            return False

        # Number literals whose exponent is beyond what Decimal supports cannot be
        # converted by to_py(); they are never integers.
        import decimal
        import re

        match = re.search(r"[eE]\\+?(\\d+)$", self.name)
        if match and int(match.group(1)) > decimal.MAX_EMAX:
            return False

        return isinstance(self.to_py(), int)
"""
assert old in s
open(p, "w").write(s.replace(old, new))
