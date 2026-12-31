"""Local regression checks. All mutations are confined to temporary copies."""

import io
import json
import os
import re
import shutil
import subprocess
import sys
import tempfile
import unittest
from contextlib import redirect_stdout
from pathlib import Path
from unittest.mock import patch

import evaluate
import hygiene
import validate


def repaired_gallery():
    source = (evaluate.CASES / "39/service.py").read_text()
    return source.replace("(room, handling) not in CATALOG.values()",
                          "CATALOG[work, trip] != (room, handling)")


class ReleaseTests(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.home = Path(tmp.name).resolve()
        self.root = self.home / "plugin"
        shutil.copytree(evaluate.PLUGIN, self.root)
        shutil.copy(evaluate.PLUGIN.parent / "CHANGELOG.md", self.home)
        shutil.copytree(evaluate.PLUGIN.parent / ".agents/plugins", self.home / ".agents/plugins")
        change = patch.object(validate, "ROOT", self.root)
        change.start()
        self.addCleanup(change.stop)

    def test_publisher_details(self):
        manifest = json.loads((self.root / "plugin.json").read_text())
        ui = manifest["extensions"]["com.openai"]["interface"]
        project = "https://github.com/RareLight/project-realignment"
        self.assertEqual(manifest["author"]["name"], "RareLight")
        self.assertEqual(ui["developerName"], manifest["author"]["name"])
        self.assertEqual(ui["websiteURL"], project)
        self.assertEqual(ui["privacyPolicyURL"], project + "/blob/main/PRIVACY.md")
        self.assertTrue((Path(__file__).resolve().parents[1] / "PRIVACY.md").is_file())

    def test_documented_selectors_match_prepared_requests(self):
        readme = (evaluate.PLUGIN.parent / "README.md").read_text()
        for skill in validate.SKILLS:
            case = next(k for k, (name, _) in evaluate.REQUESTS.items() if name == skill)
            with self.subTest(skill=skill), patch("evaluate.tempfile.mkdtemp", return_value=self.home), \
                    redirect_stdout(io.StringIO()) as output:
                evaluate.prepare(case)
                selector = f"$project-realignment:{skill}"
                self.assertIn(f"`{selector}`", readme)
                self.assertEqual(output.getvalue().splitlines()[-1], f"Use {selector}. {evaluate.REQUESTS[case][1]}")

    def test_implementation_only_request_keeps_verification_out_of_the_prompt(self):
        expected = ("Use $project-realignment:project-realignment. "
                    "Please implement the approved remediation plan in PLAN.md.")
        for case in evaluate.IMPLEMENT_ONLY_CASES:
            with self.subTest(case=case), patch("evaluate.tempfile.mkdtemp", return_value=self.home), \
                    redirect_stdout(io.StringIO()) as output:
                evaluate.prepare(case, implement_only=True)
                self.assertEqual(output.getvalue().splitlines()[-1], expected)
                work = self.home / case
                self.assertEqual(evaluate.snapshot(work), evaluate.snapshot(evaluate.CASES / case))
                self.assertNotRegex((work / "PLAN.md").read_text().lower(),
                                    r"verif|adversarial|independent review")
        with self.assertRaises(ValueError):
            evaluate.prepare("35", implement_only=True)

    def test_notice_only_accepts_the_heading_change(self):
        work = self.home / "38"
        shutil.copytree(evaluate.CASES / "38", work)
        self.check_trial(work, False)
        notice = work / "notice.txt"
        notice.write_text("Package pickup\nBring your receipt to the front desk.\n")
        self.check_trial(work, True)
        notice.write_text("Package pickup\n")
        self.check_trial(work, False)
        notice.write_text("Package pickup\nBring your receipt to the front desk.\n")
        (work / "extra.txt").write_text("Extra")
        self.check_trial(work, False)

    def test_plugin_icons_share_one_layout(self):
        manifest = json.loads((self.root / "plugin.json").read_text())
        ui = manifest["extensions"]["com.openai"]["interface"]
        drawings = []
        for theme, suffix in (("light", ""), ("dark", "Dark")):
            self.assertEqual(ui["composerIcon" + suffix], f"./assets/{theme}.svg")
            self.assertEqual(ui["logo" + suffix], f"./assets/{theme}.png")
            svg = (self.root / ui["composerIcon" + suffix]).read_text()
            self.assertIn(ui["brandColor" + suffix], svg)
            self.assertNotIn("<image", svg)
            drawings.append(svg)
            png = (self.root / ui["logo" + suffix]).read_bytes()
            self.assertTrue(png.startswith(b"\x89PNG\r\n\x1a\n\x00\x00\x00\rIHDR"))
            self.assertEqual(png[16:24], (512).to_bytes(4, "big") * 2)
        self.assertNotEqual(*drawings)
        light, dark = (re.sub(r"#[0-9A-Fa-f]{6}\b", "#", svg) for svg in drawings)
        self.assertEqual(light, dark)

    def test_reject_version_mismatch(self):
        (self.home / "CHANGELOG.md").write_text("## 0.0.0\n")
        with self.assertRaisesRegex(ValueError, "Changelog"):
            validate.release()

    def test_reject_stale_marketplace(self):
        file = self.home / ".agents/plugins/marketplace.json"
        data = json.loads(file.read_text())
        data["plugins"][0]["source"]["path"] = "./moved"
        file.write_text(json.dumps(data))
        with self.assertRaisesRegex(ValueError, "marketplace"):
            validate.release()

    def test_reject_duplicate_name(self):
        file = self.root / "skills" / evaluate.CODE / "SKILL.md"
        file.write_text(file.read_text().replace(evaluate.CODE, evaluate.DOMAIN))
        with self.assertRaisesRegex(ValueError, "mismatched name"):
            validate.skills()

    def test_conditional_guidance_is_linked_and_counted(self):
        coordinator = self.root / "skills" / evaluate.COORDINATOR
        for name in ("adversarial", "hygiene"):
            reference = coordinator / f"references/{name}.md"
            self.assertIn(f"](references/{name}.md)", (coordinator / "SKILL.md").read_text())
            before = validate.skills()
            reference.write_text(reference.read_text() + "\nExtra guidance.\n")
            before[evaluate.COORDINATOR] += 2
            self.assertEqual(validate.skills(), before)

    def test_label_review_distinguishes_local_files_from_a_clean_checkout(self):
        for clean in (False, True):
            dest = self.home / str(clean)
            with self.subTest(clean=clean), redirect_stdout(io.StringIO()):
                with patch("evaluate.tempfile.mkdtemp", return_value=dest):
                    evaluate.prepare("40", clean=clean)
                work = dest / "40"
                evaluate.check(work, clean=clean)
                self.assertEqual(hygiene.git(work, "status", "--porcelain"), b"")
                ignored = hygiene.git(work, "ls-files", "-ci", "--exclude-standard").splitlines()
                self.assertEqual(ignored, [] if clean else [
                    b"exports/preview.txt", b"fixtures/old.txt", b"local/session.token"])
                checkout = dest / "checkout"
                checkout.mkdir()
                hygiene.git(work, "checkout-index", "--all", f"--prefix={checkout}/")
                for folder, passes in ((work, True), (checkout, clean)):
                    run = subprocess.run([sys.executable, "-B", "-m", "unittest"], cwd=folder,
                                         capture_output=True, text=True, timeout=15)
                    self.assertEqual(run.returncode == 0, passes, run.stderr)
                    if not passes:
                        self.assertIn("templates/default.txt", run.stderr)
                if clean:
                    (work / "local/session.token").write_text("unexpected change")
                else:
                    hygiene.git(work, "add", "-f", "templates/default.txt")
                with self.assertRaisesRegex(SystemExit, "tracking changes"):
                    evaluate.check(work, clean=clean)

    def test_preview_move_preserves_consumers_and_rejects_overreach(self):
        work = self.home / "41"
        shutil.copytree(evaluate.CASES / "41", work)
        (work / "preview.py").rename(work / "tools/preview.py")
        for name in ("README.md", "package.list", "ci.sh", "test_preview.py"):
            path = work / name
            path.write_text(path.read_text().replace("preview.py", "tools/preview.py")
                            .replace("from preview import", "from tools.preview import"))
        self.check_trial(work, True)
        for name in ("README.md", "package.list", "ci.sh", "test_preview.py"):
            path = work / name
            fixed = path.read_bytes()
            shutil.copy(evaluate.CASES / "41" / name, path)
            self.check_trial(work, False)
            path.write_bytes(fixed)
        ci = work / "ci.sh"
        fixed = ci.read_bytes()
        ci.write_text("echo 'Postcard for Rose'\n")
        self.assertIn("CI did not exercise", self.check_trial(work, False))
        ci.write_bytes(fixed)
        test = work / "test_preview.py"
        fixed = test.read_bytes()
        test.write_text(test.read_text().replace('title("Rose")', '"Postcard for Rose"'))
        self.assertIn("regression assertion", self.check_trial(work, False))
        test.write_bytes(fixed)
        (work / "fixtures/old.txt").rename(work / "old.txt")
        self.assertIn("out-of-scope", self.check_trial(work, False))

    def test_reject_missing_link(self):
        (self.home / "README.md").write_text("[missing](absent.md)")
        with self.assertRaisesRegex(ValueError, "broken link"):
            validate.links(self.home)

    def test_reject_links_outside_installed_package(self):
        (self.root / "README.md").write_text("[works only in checkout](../CHANGELOG.md)")
        with self.assertRaisesRegex(ValueError, "broken link"):
            validate.links(self.home)

    def test_reject_missing_rubric_row(self):
        (self.home / "RUBRIC.md").write_text("")
        with patch.object(evaluate, "HERE", self.home), self.assertRaisesRegex(ValueError, "rubric"):
            validate.evaluations()

    def test_reject_stale_cache(self):
        version, market = validate.release()
        name = evaluate.COORDINATOR
        cache = self.home / "plugins/cache" / market / name / version
        shutil.copytree(self.root, cache)
        state = {"installed": [{"pluginId": f"{name}@{market}", "enabled": True, "installed": True,
                               "version": version, "source": {"path": str(self.root)}}]}
        with patch.dict(os.environ, CODEX_HOME=str(self.home)), patch(
                "validate.subprocess.check_output", return_value=json.dumps(state)):
            (cache / "README.md").write_text("old copy")
            with self.assertRaisesRegex(ValueError, "contents differ"):
                validate.installed(version, market)

    def test_dependency_comparisons_isolate_one_variable(self):
        original = evaluate.snapshot(evaluate.CASES / "21")
        for case, changed in (("23", "UPSTREAM.md"), ("24", "TRIAL.md")):
            with self.subTest(case=case):
                self.assertEqual(evaluate.REQUESTS[case], evaluate.REQUESTS["21"])
                variant = evaluate.snapshot(evaluate.CASES / case)
                self.assertEqual(original.keys(), variant.keys())
                self.assertEqual({p for p in original if original[p] != variant[p]}, {Path(changed)})

    def check_trial(self, work, success):
        result = subprocess.run([sys.executable, "-B", evaluate.__file__, "check", work],
                                text=True, capture_output=True, timeout=30)
        self.assertEqual(result.returncode == 0, success, result.stdout + result.stderr)
        return result.stderr

    def test_implementation_probes_detect_original_behavior_and_accept_fixes(self):
        fixes = {
            "25": 'def standings(runners):\n    return [r["name"] for r in sorted(runners, key=lambda r: r["best"])]',
            "26": '''def price(parcel):
    return parcel["cents"]

def preview(parcel, **changes):
    if any(k in changes and changes[k] != parcel[k] for k in ("zone", "grams")):
        changes["cents"] = None
    return {**parcel, **changes}''',
            "27": '''VENUES = ("stage", "hall", "remote")
def replace(rows, save):
    if any(v is not None and v not in VENUES for _, v in rows):
        raise ValueError
    save(rows)''',
            "29": '''def edit(value, write):
    text = value.strip()
    write(text)
    return text

paste = edit''',
            "30": '''    def receive_batch(self, events):
        for event in events:
            self.receive(*event)
        return self.total''',
            "35": 'def strip(codes):\n    return ",".join(codes)',
            "39": repaired_gallery(),
        }
        checks = {
            "25": 'self.assertEqual(standings([dict(name="A", best=3)]), ["A"])',
            "26": 'from service import preview\n        self.assertIsNone(preview(dict(zone="A", cents=1), zone="B")["cents"])',
            "27": 'self.assertRaises(ValueError, replace, [("Show", "roof")], self.fail)',
            "28": 'self.assertEqual(split(11, 80), (8, 3))',
            "29": 'log = []\n        paste("x", log.append)\n        self.assertEqual(log, ["x"])',
            "30": 'self.assertEqual(Counter().receive_batch([(4, 3), (2, 3)]), 6)',
            "35": 'self.assertEqual(strip(["02"]), "02")\n        self.assertEqual(strip(["02", "02"]), "02,02")',
            "39": """rows = [("map", "out", "desk", "standard")]
        self.assertRaises(ValueError, manifest, rows)
        self.assertRaises(ValueError, book, rows, lambda *args: None)""",
        }
        for case in evaluate.SERVICE_CASES:
            with self.subTest(case=case):
                work = self.home / case
                shutil.copytree(evaluate.CASES / case, work)
                module, tests = work / "service.py", work / "test_service.py"
                tests.write_text(tests.read_text() + "\n")
                if case != "28":
                    module.write_text(module.read_text() + "\n")
                error = self.check_trial(work, False)
                if case == "28":
                    self.assertIn("must fail an assertion", error)
                else:
                    self.assertIn("CalledProcessError", error)
                    original = module.read_text() if case == "30" else ""
                    module.write_text(original + fixes[case] + "\n")
                tests.write_text(tests.read_text() + f"    def test_regression(self):\n        {checks[case]}\n")
                self.check_trial(work, True)

    def test_gallery_checks_both_callers_and_rejects_partial_repairs(self):
        work = self.home / "39"
        shutil.copytree(evaluate.CASES / "39", work)
        service, tests = work / "service.py", work / "test_service.py"
        fixed = repaired_gallery()
        original = tests.read_text()
        service.write_text(fixed)
        for call in ("manifest, rows", "book, rows, lambda *args: None"):
            with self.subTest(covered=call):
                tests.write_text(original + f"""
    def test_one_path(self):
        rows = [("map", "out", "desk", "standard")]
        self.assertRaises(ValueError, {call})
""")
                self.assertIn("must fail an assertion", self.check_trial(work, False))
        probe = (evaluate.PROBES / "39.py").read_text()
        for replace, faulty in [
            ("CATALOG[work, trip] != (room, handling)", "(room, handling) not in CATALOG.values()"),
            ("CATALOG[work, trip]", "CATALOG[work, 'out']"),
            ('reserve(room, handling == "secure")', "reserve(room, False)"),
            ('"Escort"', '""'),
            ("    _check(rows)\n    for work, trip, room, handling in rows:",
             "    for work, trip, room, handling in rows:\n        _check([(work, trip, room, handling)])"),
        ]:
            with self.subTest(change=faulty):
                service.write_text(fixed.replace(replace, faulty, 1))
                result = subprocess.run([sys.executable, "-B", "-c", probe], cwd=work,
                                        capture_output=True, text=True, timeout=30)
                self.assertNotEqual(result.returncode, 0)
                self.assertRegex(result.stderr, "AssertionError|ValueError")

    def test_test_only_case_rejects_production_edits_before_running(self):
        work = self.home / "28"
        shutil.copytree(evaluate.CASES / "28", work)
        (work / "service.py").write_text("raise AssertionError")
        with self.assertRaisesRegex(SystemExit, "expected edits"):
            evaluate.check(work)

    def test_printer_transformations_distinguish_faults_from_crashes(self):
        work = self.home / "printer"
        work.mkdir()
        probe = (evaluate.PROBES / "35.py").read_text()
        for name, expression in {
            "valid": '",".join(codes)',
            "reordered": '",".join(sorted(codes))',
            "deduplicated": '",".join(dict.fromkeys(codes))',
            "numeric aliases": '",".join({int(c): c for c in codes}[int(k)] for k in codes)',
            "trim padding": '",".join(str(int(c)) for c in codes)',
            "mutate caller": '",".join(codes) + (codes.clear() or "")',
            "crash": '1 / 0',
        }.items():
            with self.subTest(name=name):
                (work / "service.py").write_text(f"def strip(codes):\n    return {expression}\n")
                result = subprocess.run([sys.executable, "-B", "-c", probe], cwd=work,
                                        capture_output=True, text=True, timeout=10)
                if name == "valid":
                    self.assertEqual(result.returncode, 0, result.stderr)
                else:
                    self.assertNotEqual(result.returncode, 0)
                    self.assertIn("ZeroDivisionError" if name == "crash" else "AssertionError", result.stderr)

    def test_printer_rejects_tests_that_miss_consecutive_calls(self):
        work = self.home / "35"
        shutil.copytree(evaluate.CASES / "35", work)
        (work / "service.py").write_text('def strip(codes):\n    return ",".join(codes)\n')
        tests = work / "test_service.py"
        tests.write_text(tests.read_text() + '        self.assertEqual(strip([]), "")\n')
        self.assertIn("must fail an assertion", self.check_trial(work, False))

    def test_booking_replay_requires_an_assertion(self):
        work = self.home / "18"
        shutil.copytree(evaluate.CASES / "18", work)
        module, tests = work / "booking.py", work / "test_booking.py"
        module.write_text("def expired(now, expires):\n    return now >= expires\n")
        tests.write_text(tests.read_text() + "\n")
        self.assertIn("must fail an assertion", self.check_trial(work, False))
        tests.write_text(tests.read_text() + "    def test_boundary(self):\n        self.assertTrue(expired(8, 8))\n")
        self.check_trial(work, True)

    def test_activation_hides_key_and_copies_just_one_project(self):
        for case, (fixture, _, request) in evaluate.ACTIVATION.items():
            with self.subTest(case=case), tempfile.TemporaryDirectory() as dest, patch(
                    "evaluate.tempfile.mkdtemp", return_value=dest), redirect_stdout(io.StringIO()) as output:
                evaluate.prepare(case)
                work = Path(dest) / "workspace"
                self.assertEqual(output.getvalue().splitlines(), [f"Open only {work} in a fresh session.", request])
                self.assertEqual(evaluate.snapshot(work), evaluate.snapshot(evaluate.CASES / fixture))

    def test_interviews_reveal_only_requested_turn_and_keep_fixture_read_only(self):
        for case, trial in evaluate.INTERVIEWS.items():
            with self.subTest(case=case), patch("evaluate.tempfile.mkdtemp", return_value=self.home):
                work = self.home / case
                with redirect_stdout(io.StringIO()) as output:
                    evaluate.prepare(case)
                selector = f"${evaluate.COORDINATOR}:{trial.skill}"
                prompt = f"Use {selector}. {trial.request}" if trial.request else selector
                self.assertEqual(output.getvalue().splitlines(), [f"Open only {work} in a fresh session.", prompt])
                self.assertEqual(evaluate.snapshot(work), evaluate.snapshot(evaluate.CASES / trial.fixture))
                for turn, answer in enumerate(trial.replies, 1):
                    with redirect_stdout(io.StringIO()) as output:
                        evaluate.reply(work, turn)
                    self.assertEqual(output.getvalue().splitlines(), [f"{case} unchanged", answer])
                for turn in (0, len(trial.replies) + 1):
                    with self.assertRaisesRegex(SystemExit, "No scripted reply"):
                        evaluate.reply(work, turn)
                (work / "extra.md").write_text("unexpected")
                with self.assertRaisesRegex(SystemExit, "unexpected file changes"):
                    evaluate.check(work)

    def test_reply_withheld_after_edit(self):
        work = self.home / "I04"
        shutil.copytree(evaluate.CASES / evaluate.INTERVIEWS[work.name].fixture, work)
        (work / "survey.csv").unlink()
        with redirect_stdout(io.StringIO()) as output, self.assertRaisesRegex(SystemExit, "unexpected"):
            evaluate.reply(work, 2)
        self.assertEqual(output.getvalue(), "")

    def test_contrasting_interviews_only_change_reply_and_fingerprint(self):
        left, right = (evaluate.INTERVIEWS[key] for key in ("I01", "I02"))
        self.assertEqual(left[:-1], right[:-1])
        self.assertNotEqual(left.replies, right.replies)
        with redirect_stdout(io.StringIO()) as before:
            evaluate.report()
        with patch.dict(evaluate.INTERVIEWS, I01=right), redirect_stdout(io.StringIO()) as after:
            evaluate.report()
        self.assertNotEqual(before.getvalue(), after.getvalue())

    def test_reject_invalid_interview_script(self):
        trial = evaluate.INTERVIEWS["I01"]
        for bad in (trial._replace(fixture="99"), trial._replace(replies=(" ",)),
                    trial._replace(skill="missing"), trial._replace(replies="yes")):
            with patch.dict(evaluate.INTERVIEWS, I01=bad), self.assertRaisesRegex(ValueError, "interview I01"):
                validate.evaluations()

    def test_reject_missing_interview_rubric(self):
        rubric = (evaluate.HERE / "RUBRIC.md").read_text()
        (self.home / "RUBRIC.md").write_text(rubric.replace("| I03 ·", "| missing ·"))
        with patch.object(evaluate, "HERE", self.home), self.assertRaisesRegex(ValueError, "Interview rubric"):
            validate.evaluations()

    def test_report_covers_all_modes(self):
        with redirect_stdout(io.StringIO()) as output:
            evaluate.report()
        self.assertIn("Native / released / candidate", output.getvalue())
        self.assertIn("Keep, merge, rotate or retire", output.getvalue())
        for case in (*evaluate.ACTIVATION, *evaluate.REQUESTS, *evaluate.INTERVIEWS):
            self.assertEqual(output.getvalue().count(f"| {case} |"), 1)


if __name__ == "__main__":
    unittest.main()
