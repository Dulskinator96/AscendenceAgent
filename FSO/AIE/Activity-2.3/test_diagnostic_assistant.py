"""Regression tests using Python's standard-library unittest module."""
import unittest
from diagnostic_assistant import follow_up, recommend


class RuleTests(unittest.TestCase):
    def test_all_explicit_rules(self):
        expected = {
            ("1", "no"): "NET-1", ("1", "yes"): "NET-2",
            ("2", "yes"): "PERF-1", ("2", "no"): "PERF-2",
            ("3", "yes"): "PY-1", ("3", "no"): "PY-2",
            ("4", "yes"): "APP-1", ("4", "no"): "APP-2",
        }
        for (issue, answer), identifier in expected.items():
            with self.subTest(issue=issue, answer=answer):
                actual, advice = recommend(issue, answer)
                self.assertEqual(actual, identifier)
                self.assertTrue(advice)
                self.assertTrue(follow_up(issue).endswith("?"))

    def test_invalid_answer(self):
        self.assertEqual(recommend("1", "maybe")[0], "VALIDATION")

    def test_unknown_issue(self):
        self.assertEqual(recommend("99", "yes")[0], "UNKNOWN")


if __name__ == "__main__":
    unittest.main()
