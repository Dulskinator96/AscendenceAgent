"""AscendenceAgent issue #1. Run python3 benchmark/test_dependency_rewire.py
beside transition_benchmark.py (Git blob 91443f7f828eba49433da0dc6979979cd72cf98e).
Source: https://github.com/Dulskinator96/AscendenceAgent/issues/1
"""
import unittest
from unittest.mock import patch
if __package__:
    from . import transition_benchmark as subject
else:
    import transition_benchmark as subject

XY = ("x", "<=", "y")
XZ = ("x", "<=", "z")
YZ = ("y", "<=", "z")
# Input patch, replacement, expected state, active xy, violations, incremental work.
STEPS = [
    (dict(x=4), XZ, (4,3,5,5), XZ, set(), 1),
    (dict(y=7), YZ, (4,7,5,5), YZ, {"xy","yz"}, 2),
    (dict(x=9), None, (9,7,5,5), YZ, {"xy","yz"}, 0),
    (dict(z=8,w=8), None, (9,7,8,8), YZ, set(), 3),
    (dict(y=9), XY, (9,9,8,8), XY, {"yz"}, 2),
    (dict(x=10), None, (10,9,8,8), XY, {"xy","yz"}, 1),
    (dict(y=10,z=10,w=10), None, (10,10,10,10), XY, set(), 3),
]

class DependencyRewire(unittest.TestCase):
    def check_engine(self, cls, incremental):
        engine = cls()
        with patch.object(subject, "violated", wraps=subject.violated) as probe:
            for step, (updates, edit, values, active, bad, count) in enumerate(STEPS, 1):
                with self.subTest(step=step):
                    probe.reset_mock()
                    result, checks = engine.step(dict(updates), {"xy": edit} if edit else {})
                    rules = {"xy": active, "yz": YZ, "zw": ("z", "==", "w")}
                    self.assertEqual(engine.state, dict(zip("xyzw", values)))
                    self.assertEqual(engine.rules, rules)
                    self.assertEqual(result, bad)
                    self.assertEqual(engine.bad, bad)
                    if incremental:
                        expected = {f: {k for k, rule in rules.items() if f in rule[::2]}
                                    for f in "xyzw"}
                        self.assertEqual(engine.index, {f: v for f, v in expected.items() if v})
                    self.assertEqual(probe.call_count, count if incremental else 3)
                    self.assertEqual(checks, probe.call_count)

    def test_full(self):
        self.check_engine(subject.Full, False)

    def test_incremental(self):
        self.check_engine(subject.Incremental, True)

if __name__ == "__main__":
    unittest.main()
