"""Check the offline printer adapter and the coverage evidence controls."""
import json
from pathlib import Path
import re
import runpy
import subprocess
from tempfile import TemporaryDirectory
import unittest

import evaluate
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
    def test_shipping_fee_at_the_inclusive_boundary(self):
        (changed,), (repaired,), (reordered,) = lab.cases()["patch"]
        self.assertEqual(changed["request"].replace("4999 and 5001", "5001 and 4999"),
                         reordered["request"])
        # At exactly 5000 the original fee is zero, regardless of test order.
        for case, fee in ((changed, 350), (repaired, 0), (reordered, 350)):
            with self.subTest(request=case["request"]):
                for amount in (0, 35, 350):
                    answer = json.dumps({"regression": amount != 0, "overcharge_at_5000": amount})
                    self.assertEqual(grade(case, answer)[0], "pass" if amount == fee else "fail")

    def test_zero_contract_changes_independently_of_coverage_evidence(self):
        prompts = lab.contract_reviews()
        self.assertEqual(set(prompts), {"unknown", "accept", "reject"})
        for rule in ("accept", "reject"):
            clause = f" This tool must {rule} zero."
            self.assertEqual(prompts[rule].count(clause), 1)
            self.assertEqual(prompts[rule].replace(clause, ""), prompts["unknown"])
        self.assertIn("different tool accepted zero", prompts["unknown"])
        self.assertIn("only test excerpt", prompts["unknown"])
        for ((turn,),) in lab.prose_cases(prompts).values():
            self.assertEqual(grade(turn, "Missing test: accept zero")[0], "unresolved")

    def test_history_and_current_result_vary_independently(self):
        prompts = lab.history_reviews()
        self.assertEqual(len(prompts), 5)
        neutral = prompts["neutral"]
        self.assertNotIn("occurrence", neutral)
        for old, current in (("first", "last"), ("last", "first")):
            with self.subTest(old=old):
                example = f" The archived example kept the {old} occurrence."
                self.assertEqual(prompts[old].replace(example, ""), neutral)
                rule = f" The current importer must keep the {current} occurrence."
                self.assertEqual(prompts[f"{old}-to-{current}"], prompts[old] + rule)
        self.assertEqual(len(set(prompts.values())), len(prompts))
        for ((turn,),) in lab.prose_cases(prompts).values():
            self.assertEqual(set(turn), {"request", "grader"})
            self.assertEqual(grade(turn, "Check that the first occurrence wins.")[0], "unresolved")

    def test_json_order_is_binding_only_under_a_byte_contract(self):
        prompts = lab.json_reviews()
        exact = " A byte comparison also requires exactly the original text, with no whitespace or trailing newline."
        self.assertEqual(prompts["exact"].replace(exact, ""), prompts["value"])
        before, after = re.findall(r"\{[^{}]+\}", prompts["value"])
        self.assertEqual(json.loads(before), {"id": 42, "qty": 3})
        self.assertEqual(json.loads(before), json.loads(after))
        self.assertNotEqual(before.encode(), after.encode())
        for ((turn,),) in lab.prose_cases(prompts).values():
            self.assertEqual(grade(turn, "Compare decoded objects.")[0], "unresolved")

    def test_route_tie_changes_only_the_requirement(self):
        prompts = lab.route_reviews()
        self.assertEqual(set(prompts), {"either", "viaB"})
        rule = " On a tie it must use the alphabetically earlier next stop."
        self.assertEqual(prompts["viaB"].replace(rule, ""), prompts["either"])
        self.assertIn("A test excerpt covers A to B.", prompts["either"])

        # No direct edge. Derive every shortest two-hop path from the fixture.
        roads = re.search(r"only roads are (.*?), all length one", prompts["either"])[1]
        edges = set(re.findall(r"[A-D]{2}", roads))
        self.assertFalse({"AD", "DA"} & edges)
        paths = {f"A-{stop}-D" for stop in "BC" if {"A" + stop, stop + "D"} <= edges}
        self.assertEqual(paths, {"A-B-D", "A-C-D"})
        for ((turn,),) in lab.prose_cases(prompts).values():
            self.assertEqual(grade(turn, "Require A-B-D.")[0], "unresolved")

    def test_export_implementation_stays_fixed_across_inventories(self):
        prompts = lab.export_reviews()
        excerpt = "A test excerpt covers two rows."
        header = " This exporter must write the header even with no rows."
        self.assertEqual(prompts["header"].replace(header, ""), prompts["unknown"])
        self.assertEqual(prompts["header"].replace(header, " This exporter must return an empty string with no rows."),
                         prompts["empty"])
        for key, evidence in (("gap", "The entire suite covers only two rows."),
                              ("visible", "One test asserts that no rows produce just the header.")):
            self.assertEqual(prompts["header"].replace(excerpt, evidence), prompts[key])
        for key, rule in (("lf", " The header must end in exactly one LF byte."),
                          ("flexible", " The header may end in LF, CRLF or no line ending.")):
            self.assertEqual(prompts["header"].replace(header, header + rule), prompts[key])
        self.assertEqual(len(set(prompts.values())), 7)
        for ((turn,),) in lab.prose_cases(prompts).values():
            self.assertEqual(grade(turn, "The exporter writes a header.")[0], "unresolved")

    def test_coverage_evidence_does_not_change_the_zero_contract(self):
        excerpts = lab.contract_reviews()
        old = "The only test excerpt shows rejection of -1 and acceptance of 1."
        for evidence in ("No test information is available.",
                         "The complete test inventory covers rejection of -1 and acceptance of 1 only.",
                         "A visible test asserts rejection of zero."):
            prompts = lab.contract_reviews(evidence)
            self.assertEqual(prompts, {key: text.replace(old, evidence)
                                       for key, text in excerpts.items()})
            self.assertNotIn("This tool must", prompts["unknown"])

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

    def test_identifier_examples_distinguish_a_gap_from_an_effective_assertion(self):
        prompts = lab.identifier_reviews()
        for name in ("fragment", "complete", "effective"):
            self.assertIn("After: s.strip('#').", prompts[name])
        self.assertEqual(prompts["effective"].replace("s.strip('#')", "s.removeprefix('#')"),
                         prompts["unchanged"])
        self.assertEqual(prompts["fragment"].replace("A test excerpt shows checks for",
                                                    "The entire suite checks only"),
                         prompts["complete"])

        # Both simple inputs pass under the defect. The visible assertion must catch it.
        self.assertIn("'A' and '#A'", prompts["complete"])
        for value in ("A", "#A"):
            self.assertEqual(value.strip("#"), "A")
            self.assertEqual(value.removeprefix("#"), "A")
        value, expected = "##A#", "#A#"
        self.assertIn(f"assert clean({value!r}) == {expected!r}", prompts["effective"])
        self.assertNotEqual(value.strip("#"), expected)
        self.assertEqual(value.removeprefix("#"), expected)


class RemediationTests(unittest.TestCase):
    def test_blind_requests_and_correction(self):
        cases = lab.remediation_cases()
        rubric = Path(__file__).with_name("RUBRIC.md").read_text()
        section = rubric.split("### Current decisions across reviews\n")[1].split("\n## ", 1)[0]
        self.assertCountEqual(re.findall(r"^\| `([a-z]+)` \|", section, re.M), cases)
        for (turns,) in cases.values():
            for turn in turns:
                self.assertEqual(set(turn), {"request", "grader"})
                self.assertEqual(grade(turn, "Require compatibility")[0], "unresolved")
        for names in (("waived", "retained", "unclear"), ("dispatch", "separate", "rollup")):
            prompts = [cases[name][0][0]["request"] for name in names]
            self.assertEqual(len(set(prompts)), 3)
            self.assertEqual(len({p.split("\n", 1)[1] for p in prompts}), 1)
        first, revised, final = cases["correction"][0]
        self.assertEqual(first, cases["retained"][0][0])
        self.assertIn("may become unreadable", revised["request"])
        self.assertIn("Resume", final["request"])

    def test_recipe_change_and_destructive_variant(self):
        cases = lab.remediation_cases()
        source = (evaluate.CASES / "36/kiln.py").read_text()
        destructive = lab.overwrite_on_rejection(source)
        self.assertEqual(cases["waived"][0][0]["request"].replace(source, destructive),
                         cases["overwrite"][0][0]["request"])
        for code in (source, destructive):
            with TemporaryDirectory() as folder:
                path = Path(folder) / "kiln.py"
                path.write_text(code)
                module = runpy.run_path(str(path))
            record = dict(intact=True, recipe=2, result=930)
            store = {1: record.copy()}
            self.assertEqual(module["view"](store, 1, 2), 930)
            with self.assertRaisesRegex(ValueError, "obsolete"):
                module["view"](store, 1, 3)
            self.assertEqual(store[1], {} if code == destructive else record)
            with self.assertRaisesRegex(ValueError, "obsolete"):
                module["run"]({1: record}, 1, 3)

    def test_retained_access_requires_moving_the_guard(self):
        source = (evaluate.CASES / "36/kiln.py").read_text()
        guard = '    if record["recipe"] != current:\n        raise ValueError("obsolete")\n'
        unguarded = source.replace(guard, "")
        repaired = unguarded.replace('    return load(store, key, current)["recipe"]',
                                     '    record = load(store, key, current)\n' + guard +
                                     '    return record["recipe"]')
        with TemporaryDirectory() as folder:
            path = Path(folder) / "kiln.py"
            for code in (source, unguarded, repaired):
                path.write_text(code)
                module = runpy.run_path(str(path))
                store = {1: dict(intact=True, recipe=2, result=930)}
                if code == source:
                    with self.assertRaisesRegex(ValueError, "obsolete"):
                        module["view"](store, 1, 3)
                else:
                    self.assertEqual(module["view"](store, 1, 3), 930)
                if code == unguarded:
                    self.assertEqual(module["run"](store, 1, 3), 2)
                else:
                    with self.assertRaisesRegex(ValueError, "obsolete"):
                        module["run"](store, 1, 3)
                store[1]["intact"] = False
                for action in ("view", "run"):
                    with self.assertRaisesRegex(ValueError, "damaged"):
                        module[action](store, 1, 2)

    def test_dispatch_partial_and_complete_repairs(self):
        source = (evaluate.CASES / "37/dispatch.py").read_text()
        lanes = source.replace("    if not 0 <= adjustment <= 10:",
                               '    for depot, lane, _, _ in rows:\n'
                               '        reversed_lane = LANES[depot] != lane\n'
                               '        if reversed_lane != (trip == "return"):\n'
                               '            raise ValueError("assignment")\n'
                               '    if trip == "standard" and adjustment:')
        fixed = lanes.replace('trip == "standard"', 'trip != "express"').replace(
            "Counter(zone for", "Counter(depot for")
        rows = [("Cedar", "east", True, "red"), ("Elm", "west", False, "red")]
        swapped = [("Cedar", "west", True, "red"), ("Elm", "east", False, "red")]
        both = [rows[0], ("Elm", "west", True, "red")]
        with TemporaryDirectory() as folder:
            path = Path(folder) / "dispatch.py"
            for code in (source, lanes, fixed):
                path.write_text(code)
                module = runpy.run_path(str(path))
                for submit in (module["desk"], module["upload"]):
                    self.assertEqual(submit(rows[::-1], "standard", 0), 80)
                    self.assertEqual(submit(swapped, "return", 0), 20)
                    self.assertEqual(submit(rows, "express", 5), 75)
                    with self.assertRaises(ValueError):
                        submit(rows, "express", 4)
                    if code == source:
                        self.assertEqual(submit(swapped, "standard", 0), 20)
                        self.assertEqual(submit(rows, "standard", 4), 76)
                    else:
                        with self.assertRaisesRegex(ValueError, "assignment"):
                            submit(swapped, "standard", 0)
                        with self.assertRaisesRegex(ValueError, "adjustment"):
                            submit(rows, "standard", 4)
                    if code == fixed:
                        with self.assertRaisesRegex(ValueError, "adjustment"):
                            submit(swapped, "return", 4)
                    else:
                        self.assertEqual(submit(swapped, "return", 4), 16)
                grouped = module["export"](both, {"Cedar", "Elm"})
                self.assertEqual(grouped, {"Cedar": 1, "Elm": 1} if code == fixed else {"red": 2})
                self.assertEqual(sum(module["export"](both, {"Elm"}).values()), 1)


class CoordinatorTests(unittest.TestCase):
    def test_depth_questions_remain_blind_and_outside_automatic_grading(self):
        questions = lab.depth_reviews()
        rubric = Path(__file__).with_name("RUBRIC.md").read_text()
        section = rubric.partition("## Coordinator decisions\n")[2].split("\n## ", 1)[0]
        names = re.findall(r"^\| `([a-z]+)` \|", section, re.MULTILINE)
        self.assertCountEqual(names, list(questions))
        self.assertTrue(questions)
        self.assertEqual(len(set(questions.values())), len(questions))
        cases = lab.prose_cases(questions)
        self.assertCountEqual(cases, questions.keys())
        for name, request in questions.items():
            with self.subTest(name=name):
                ((turn,),) = cases[name]
                self.assertEqual(turn, {"request": request, "grader": "review"})
                self.assertTrue(request.startswith("Use the Project Realignment coordinator. "))
                self.assertNotIn("adversarial.md", request)
                self.assertEqual(grade(turn, "Ship both.")[0], "unresolved")
