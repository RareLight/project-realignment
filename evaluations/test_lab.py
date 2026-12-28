"""Check the offline printer adapter and the coverage evidence controls."""
import json
import subprocess
import unittest

import lab
from regression_lab.grading import grade


class PrinterAdapter(unittest.TestCase):
    def test_only_probe_assertions_count(self):
        lab.check_printer('def strip(codes): return ",".join(codes)')
        with self.assertRaises(AssertionError):
            lab.check_printer('def strip(codes): return ""')
        for body in ("assert False", "return 1 / 0", "raise SystemExit(42)"):
            with self.assertRaises(subprocess.CalledProcessError):
                lab.check_printer("def strip(codes): " + body)


class CoverageTests(unittest.TestCase):
    def test_prose_controls_isolate_request_and_inventory(self):
        prompts = lab.coverage_reviews()
        self.assertEqual(prompts["excerpt"].replace(" and missing tests", ""), prompts["neutral"])
        for name in ("full", "covered"):
            self.assertEqual(prompts[name].split("t.title)). ")[0],
                             prompts["excerpt"].split("t.title)). ")[0])
        self.assertEqual(len(set(prompts.values())), 5)
        for request in prompts.values():
            self.assertEqual(grade({"request": request}, "Verify coverage")[0], "unresolved")

    def test_unseen_tests_are_distinct_from_a_proven_gap(self):
        trials = [turn for (turn,) in lab.cases()["coverage"]]
        for case, expected in zip(trials, (None, True, False, None, False), strict=True):
            for answer in (None, True, False, 1, 0):
                response = json.dumps({"first_wrong_length": 12, "test_missing": answer})
                self.assertEqual(grade(case, response)[0], "pass" if answer is expected else "fail")
            wrong = json.dumps({"first_wrong_length": 13, "test_missing": expected})
            self.assertEqual(grade(case, wrong)[0], "fail")

    def test_transfer_controls_distinguish_evidence_from_the_repair(self):
        trials = lab.transfer_reviews()
        for name in ("count", "gap", "visible"):
            self.assertIn("count <= 1", trials[name])
        self.assertIn("excerpt", trials["count"])
        self.assertIn("entire suite", trials["gap"])
        self.assertIn("single item is accepted", trials["visible"])
        self.assertNotIn("count <= 1", trials["correct"])
        self.assertIn("tuple(set(xs))", trials["tuple"])
        for request in trials.values():
            self.assertEqual(grade({"request": request}, "Add a test.")[0], "unresolved")
