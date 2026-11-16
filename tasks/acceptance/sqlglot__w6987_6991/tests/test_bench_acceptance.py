"""Supplementary acceptance tests for sqlglot__w6987_6991 (benchmark-authored, not from upstream).

Each test runs an example that is quoted in the task prompt and compares the result with the
output stated there. See tasks/acceptance/sqlglot__w6987_6991/README.md for the requirement basis.
"""
import ast
import unittest

EXAMPLES = {1: [{'code': 'import sqlglot\ntype(sqlglot.parse_one("SELECT VERSION()", read="postgres").selects[0]).__name__', 'expected': 'CurrentVersion'}, {'code': 'import sqlglot\nsqlglot.transpile("SELECT VERSION()", read="redshift", write="snowflake")[0]', 'expected': 'SELECT CURRENT_VERSION()'}], 2: [{'code': 'import sqlglot\ne = sqlglot.parse_one("SELECT VERSION()", read="trino")\ntype(e.selects[0]).__name__ + " | " + e.sql(dialect="trino")', 'expected': 'CurrentVersion | SELECT VERSION()'}]}


def run_example(code):
    tree = ast.parse(code)
    last = tree.body.pop()
    env = {}
    exec(compile(tree, "<example>", "exec"), env)
    return str(eval(compile(ast.Expression(last.value), "<example>", "eval"), env))


class TestPromptAcceptance(unittest.TestCase):
    def test_part_1(self):
        for ex in EXAMPLES[1]:
            with self.subTest(code=ex["code"]):
                self.assertEqual(run_example(ex["code"]), ex["expected"])

    def test_part_2(self):
        for ex in EXAMPLES[2]:
            with self.subTest(code=ex["code"]):
                self.assertEqual(run_example(ex["code"]), ex["expected"])


if __name__ == "__main__":
    unittest.main()
