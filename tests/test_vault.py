import csv
import io
import pathlib
import re
import sys
import tempfile
import unittest
from contextlib import redirect_stdout

ROOT = pathlib.Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "tools"))

import build_docs  # noqa: E402
import check_vault  # noqa: E402
import first_job  # noqa: E402
from vault_data import DataError, load_jobs, load_plan, load_payback_tests  # noqa: E402

ALL_YES = {t: True for t in first_job.TEST_IDS}


def row(name="Job", **kw):
    base = {"job": name, "runs_per_week": 40.0, "minutes_per_run": 8.0, "hourly_cost": 35.0, "ai_share": 0.7,
            "check_minutes": 1.0, "setup_hours": 6.0, "monthly_ai_cost": 30.0, "answers": dict(ALL_YES)}
    base.update(kw)
    return base


class DataTests(unittest.TestCase):
    def test_counts(self):
        self.assertEqual(len(load_payback_tests()), 25)
        self.assertEqual(len(load_jobs()), 50)
        self.assertEqual(len(load_plan()), 30)

    def test_gates_are_the_first_three(self):
        self.assertEqual([t["id"] for t in load_payback_tests() if t["gate"]], ["T01", "T02", "T03"])

    def test_every_job_is_complete(self):
        for j in load_jobs():
            self.assertEqual((len(j["rules"]), len(j["checks"]), len(j["never"])), (3, 3, 2), j["id"])
            self.assertGreaterEqual(len(j["inputs"]), 2, j["id"])

    def test_seven_departments(self):
        self.assertEqual(len({j["dept"] for j in load_jobs()}), 7)

    def test_broken_line_is_reported(self):
        with tempfile.TemporaryDirectory() as d:
            import vault_data
            original = vault_data.DATA
            try:
                vault_data.DATA = pathlib.Path(d)
                (pathlib.Path(d) / "tests.txt").write_text("T01 | only | two\n")
                with self.assertRaises(DataError):
                    vault_data.load_payback_tests()
            finally:
                vault_data.DATA = original


class ScoreTests(unittest.TestCase):
    def test_all_yes_is_100(self):
        s = first_job.score(ALL_YES)
        self.assertEqual(s["points"], 100)
        self.assertTrue(s["gates_passed"])

    def test_failed_gate_blocks_first_job(self):
        a = dict(ALL_YES, T03=False)
        s = first_job.score(a)
        self.assertEqual(s["points"], 96)
        self.assertFalse(s["gates_passed"])
        self.assertEqual(s["failed_gates"], ["T03"])

    def test_gate_failure_beats_higher_score_in_ranking(self):
        high_but_gated = row("High", answers=dict(ALL_YES, T01=False))
        low_but_clear = row("Low", answers=dict({t: False for t in first_job.TEST_IDS}, T01=True, T02=True, T03=True))
        ranked = first_job.rank([high_but_gated, low_but_clear])
        self.assertEqual(ranked[0]["job"], "Low")


class PaybackTests(unittest.TestCase):
    def test_worked_example(self):
        p = first_job.payback(row())
        self.assertAlmostEqual(p["net_minutes_per_run"], 4.6, places=2)
        self.assertAlmostEqual(p["hours_saved_month"], 13.29, places=1)
        self.assertAlmostEqual(p["value_month"], 465.1, places=0)
        self.assertAlmostEqual(p["payback_weeks"], 2.1, places=1)

    def test_check_longer_than_saving_never_pays(self):
        p = first_job.payback(row(check_minutes=10.0))
        self.assertEqual(p["net_minutes_per_run"], 0.0)
        self.assertIsNone(p["payback_weeks"])

    def test_tool_cost_above_value_never_pays(self):
        p = first_job.payback(row(monthly_ai_cost=10000.0))
        self.assertIsNone(p["payback_weeks"])

    def test_zero_setup_pays_back_at_once(self):
        self.assertEqual(first_job.payback(row(setup_hours=0.0))["payback_weeks"], 0.0)


class CsvTests(unittest.TestCase):
    def write(self, d, rows, header=None):
        path = pathlib.Path(d) / "jobs.csv"
        with open(path, "w", newline="") as f:
            w = csv.writer(f)
            w.writerow(header or first_job.COLUMNS)
            for r in rows:
                w.writerow(r)
        return path

    def good_row(self, name="A"):
        return [name, 40, 8, 35, 0.7, 1, 6, 30] + ["y"] * 25

    def test_loads_good_file(self):
        with tempfile.TemporaryDirectory() as d:
            rows = first_job.load_jobs_csv(self.write(d, [self.good_row()]))
            self.assertEqual(rows[0]["job"], "A")
            self.assertTrue(all(rows[0]["answers"].values()))

    def test_missing_column(self):
        with tempfile.TemporaryDirectory() as d:
            path = self.write(d, [], header=["job"])
            with self.assertRaises(first_job.JobsFileError) as e:
                first_job.load_jobs_csv(path)
            self.assertIn("missing these columns", str(e.exception))

    def test_bad_yes_no(self):
        with tempfile.TemporaryDirectory() as d:
            r = self.good_row()
            r[8] = "maybe"
            with self.assertRaises(first_job.JobsFileError) as e:
                first_job.load_jobs_csv(self.write(d, [r]))
            self.assertIn("T01", str(e.exception))

    def test_bad_number_and_share(self):
        with tempfile.TemporaryDirectory() as d:
            r = self.good_row()
            r[1] = "lots"
            with self.assertRaises(first_job.JobsFileError):
                first_job.load_jobs_csv(self.write(d, [r]))
            r = self.good_row()
            r[4] = 1.5
            with self.assertRaises(first_job.JobsFileError):
                first_job.load_jobs_csv(self.write(d, [r]))

    def test_empty_file(self):
        with tempfile.TemporaryDirectory() as d:
            with self.assertRaises(first_job.JobsFileError):
                first_job.load_jobs_csv(self.write(d, []))

    def test_cli_missing_file_is_friendly(self):
        buf = io.StringIO()
        with redirect_stdout(buf):
            code = first_job.main(["rank", "/nonexistent/nothing.csv"])
        self.assertEqual(code, 2)
        self.assertIn("Problem", buf.getvalue())


class SampleAndInterviewTests(unittest.TestCase):
    def test_sample_ranking(self):
        ranked = first_job.rank(first_job.load_jobs_csv(ROOT / "samples" / "sample-jobs.csv"))
        self.assertEqual(len(ranked), 12)
        self.assertEqual(ranked[0]["job"], "Reply to new enquiries")
        self.assertEqual(sum(1 for r in ranked if r["gates_passed"]), 6)
        self.assertTrue(all(r["gates_passed"] for r in ranked[:6]))

    def test_interview_like_a_viewer(self):
        answers = iter(["Chase overdue invoices", "25", "6", "35", "0.8", "1", "4", "30"] + ["y"] * 25)
        said = []
        with tempfile.TemporaryDirectory() as d:
            path = pathlib.Path(d) / "my-jobs.csv"
            name = first_job.interview(str(path), inp=lambda prompt: next(answers), out=said.append)
            self.assertEqual(name, "Chase overdue invoices")
            ranked = first_job.rank(first_job.load_jobs_csv(path))
            self.assertEqual(ranked[0]["points"], 100)
            self.assertTrue(any("100 out of 100" in s for s in said))

    def test_interview_retries_bad_input(self):
        seq = ["Job", "abc", "10", "5", "20", "2", "0.5", "1", "2", "10"] + ["x", "n"] * 25
        answers = iter(seq)
        said = []
        with tempfile.TemporaryDirectory() as d:
            first_job.interview(str(pathlib.Path(d) / "j.csv"), inp=lambda p: next(answers), out=said.append)
        self.assertTrue(any("number" in s for s in said))
        self.assertTrue(any("share between 0 and 1" in s or "y or n" in s for s in said))

    def test_report_names_the_gates_and_the_maths(self):
        ranked = first_job.rank(first_job.load_jobs_csv(ROOT / "samples" / "sample-jobs.csv"))
        text = first_job.report_text(ranked[0])
        for needle in ("T01: passed", "Weeks to pay back the setup: 2.1", "not a promise of savings"):
            self.assertIn(needle, text)

    def test_unknown_job_in_report(self):
        ranked = first_job.rank(first_job.load_jobs_csv(ROOT / "samples" / "sample-jobs.csv"))
        with self.assertRaises(first_job.JobsFileError):
            first_job.pick_job(ranked, "No such job")

    def test_template_header(self):
        with tempfile.TemporaryDirectory() as d:
            path = pathlib.Path(d) / "t.csv"
            first_job.write_template(str(path))
            self.assertEqual(path.read_text().strip().split(","), first_job.COLUMNS)
        shipped = (ROOT / "templates" / "jobs-template.csv").read_text().strip().split(",")
        self.assertEqual(shipped, first_job.COLUMNS)


class DocumentTests(unittest.TestCase):
    def test_documents_up_to_date(self):
        self.assertEqual(build_docs.main(["--check"]), 0)

    def test_every_card_has_its_parts(self):
        cards = list((ROOT / "jobs").rglob("*.md"))
        self.assertEqual(len(cards), 50)
        for c in cards:
            t = c.read_text()
            for needle in ("## The prompt", "```text", "[PASTE YOUR WRITTEN ANSWER HERE", "## The one minute check",
                           "You must never:", "Do not guess."):
                self.assertIn(needle, t, c.name)

    def test_prompt_is_written_from_the_owner_side(self):
        for c in (ROOT / "jobs").rglob("*.md"):
            prompt = c.read_text().split("```text")[1].split("```")[0]
            before_bracket = prompt.split("[PASTE YOUR WRITTEN ANSWER HERE")[0]
            self.assertIsNone(re.search(r"\byour\b", before_bracket, re.I), c.name)

    def test_prompt_document_lists_all_25_tests(self):
        text = (ROOT / "01-PASTE-THIS-INTO-YOUR-AI.md").read_text()
        for n in range(1, 26):
            self.assertIn(f"T{n:02d}", text)
        self.assertIn("(GATE)", text)

    def test_plan_days_in_order(self):
        text = (ROOT / "05-THE-30-DAY-PAYBACK-PLAN.md").read_text()
        days = [int(n) for n in re.findall(r"^### Day (\d+):", text, re.M)]
        self.assertEqual(days, list(range(1, 31)))

    def test_vault_checker_passes(self):
        self.assertEqual(check_vault.problems(), [])


class SafetyTests(unittest.TestCase):
    def test_tools_never_touch_the_network(self):
        for name in ("first_job.py", "build_docs.py", "check_vault.py", "vault_data.py"):
            src = (ROOT / "tools" / name).read_text()
            for banned in ("import socket", "urllib", "requests", "http.client", "subprocess", "os.system"):
                self.assertNotIn(banned, src, f"{name} uses {banned}")

    def test_readme_counts_match_the_data(self):
        text = (ROOT / "README.md").read_text()
        self.assertRegex(text, r"\| 50 \|")
        self.assertRegex(text, r"\| 25 \|")
        self.assertIn("30 days", text)


if __name__ == "__main__":
    unittest.main()
