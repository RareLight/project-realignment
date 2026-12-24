"""Local regression checks. All mutations are confined to temporary copies."""

import io
import json
import os
import re
import shutil
import tempfile
import unittest
from contextlib import redirect_stdout
from pathlib import Path
from unittest.mock import patch

import evaluate
import validate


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
        for case in (*evaluate.ACTIVATION, *evaluate.REQUESTS, *evaluate.INTERVIEWS):
            self.assertEqual(output.getvalue().count(f"| {case} |"), 1)


if __name__ == "__main__":
    unittest.main()
