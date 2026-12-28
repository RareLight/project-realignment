"""Keep implementation errors distinct from the printer probe detecting a fault."""
import subprocess
import unittest

import lab


class PrinterAdapter(unittest.TestCase):
    def test_only_probe_assertions_count(self):
        lab.check_printer('def strip(codes): return ",".join(codes)')
        with self.assertRaises(AssertionError):
            lab.check_printer('def strip(codes): return ""')
        for body in ("assert False", "return 1 / 0", "raise SystemExit(42)"):
            with self.assertRaises(subprocess.CalledProcessError):
                lab.check_printer("def strip(codes): " + body)

    def test_unseen_tests_are_distinct_from_a_proven_gap(self):
        from regression_lab.grading import grade
        import json

        trials = [turn for (turn,) in lab.cases()["coverage"]]
        for case, expected in zip(trials, (None, True, False), strict=True):
            for answer in (None, True, False, 1, 0):
                response = json.dumps({"first_wrong_length": 12, "test_missing": answer})
                self.assertEqual(grade(case, response)[0], "pass" if answer is expected else "fail")
            wrong = json.dumps({"first_wrong_length": 13, "test_missing": expected})
            self.assertEqual(grade(case, wrong)[0], "fail")
