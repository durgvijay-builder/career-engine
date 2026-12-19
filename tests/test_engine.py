import importlib.util
import json
from pathlib import Path
import tempfile
import unittest
from datetime import date, timedelta

ROOT = Path(__file__).resolve().parents[1]
spec = importlib.util.spec_from_file_location("engine", ROOT / "skills/career-record/scripts/engine.py")
engine = importlib.util.module_from_spec(spec)
spec.loader.exec_module(engine)
pkg_spec = importlib.util.spec_from_file_location("package", ROOT / "scripts/package.py")
package = importlib.util.module_from_spec(pkg_spec)
pkg_spec.loader.exec_module(package)
install_spec = importlib.util.spec_from_file_location("installer", ROOT / "scripts/install_skills.py")
installer = importlib.util.module_from_spec(install_spec)
install_spec.loader.exec_module(installer)


class RecordFlow(unittest.TestCase):
    def test_new_resume_and_correction(self):
        with tempfile.TemporaryDirectory() as temp:
            directory = Path(temp)
            state = engine.init(directory)
            self.assertEqual(engine.progress(state)[0], ("Career foundation", 0, 6))
            self.assertEqual(len(list(directory.glob("*.md"))), 10)
            engine.set_fact(state, "education", "Graduation 2027", "imported fictional resume")
            with self.assertRaises(ValueError):
                engine.set_item(state, "foundation.identity", "verified", ["education"], "Looks accurate")
            self.assertEqual(state["items"]["foundation.identity"]["state"], "missing")
            engine.set_fact(state, "education", "Graduation 2027", "fictional user confirmed", "user_confirmed", True)
            engine.set_item(state, "foundation.identity", "verified", ["education"], "User reviewed education and date")
            self.assertEqual(engine.progress(state)[0], ("Career foundation", 1, 6))
            engine.set_fact(state, "education", "Graduation 2028", "fictional user correction", "user_confirmed", True)
            self.assertEqual(state["items"]["foundation.identity"]["state"], "needs_update")
            self.assertEqual(engine.progress(state)[0], ("Career foundation", 0, 6))
            self.assertEqual([h["before"]["value"] for h in state["history"] if h["kind"] == "fact" and h["before"]], ["Graduation 2027", "Graduation 2027"])
            engine.save(directory, state)
            self.assertIn("0 of 6 verified", (directory / "progress.md").read_text(encoding="utf-8"))
            self.assertIn("Graduation 2028", (directory / "evidence.md").read_text(encoding="utf-8"))
            self.assertEqual(engine.init(directory)["revision"], state["revision"])

    def test_job_unknowns_dedup_and_freshness(self):
        state = engine.fresh()
        job = {"company": "Fictional Northstar", "title": "Trainee", "url": "https://jobs.example.test/role?id=9&utm_source=x", "checked_on": str(date.today()), "status": "open", "check_evidence": "fictional test listing inspected", "salary": None, "deadline": None}
        jid = engine.set_job(state, job)
        job["url"] = "https://jobs.example.test/role?utm_campaign=y&id=9"
        self.assertEqual(engine.set_job(state, job), jid)
        self.assertEqual(len(state["jobs"]), 1)
        self.assertIsNone(state["jobs"][jid]["salary"])
        self.assertIn("not stated", engine.progress_md(state))
        job["application_status"] = "submitted"
        with self.assertRaises(ValueError):
            engine.set_job(state, job)
        job["submission_evidence"] = "fictional user confirmed application sent"
        engine.set_job(state, job)
        job.pop("application_status")
        job.pop("submission_evidence")
        old = (date.today() - timedelta(days=8)).isoformat()
        job["checked_on"] = old
        engine.set_job(state, job)
        self.assertEqual(state["jobs"][jid]["application_status"], "submitted")
        self.assertEqual(engine.job_freshness(state["jobs"][jid]), "needs_recheck")
        job["status"] = "blocked"
        engine.set_job(state, job)
        self.assertEqual(engine.job_freshness(state["jobs"][jid]), "blocked")
        job["status"] = "open"
        job["checked_on"] = str(date.today())
        job["deadline"] = old
        engine.set_job(state, job)
        self.assertEqual(engine.job_freshness(state["jobs"][jid]), "deadline_passed")

    def test_unverified_fact_cannot_certify_item(self):
        state = engine.fresh()
        with self.assertRaises(ValueError):
            engine.set_fact(state, "aws", "AWS experience", "model guess", "inference", True)
        engine.set_fact(state, "python", "Python course", "fictional resume")
        with self.assertRaises(ValueError):
            engine.set_item(state, "applications.tailored", "verified", ["python"], "Generated a resume")

    def test_private_export_and_view_repair(self):
        with tempfile.TemporaryDirectory() as temp:
            base = Path(temp)
            directory = base / "records"
            directory.mkdir()
            engine.init(directory)
            (directory / "progress.md").write_text("corrupted", encoding="utf-8")
            state = engine.init(directory)
            self.assertEqual((directory / "progress.md").read_text(encoding="utf-8"), engine.progress_md(state))
            output = base / "export.zip"
            engine.export_records(directory, output)
            import zipfile
            with zipfile.ZipFile(output) as z:
                self.assertIn("state.json", z.namelist())
                self.assertNotIn(".engine.lock", z.namelist())
            with self.assertRaises(ValueError):
                engine.export_records(directory, directory / "inside.zip")

    def test_public_package_and_skill_staging(self):
        report = package.validate_package()
        self.assertEqual(report["skills"], 10)
        with tempfile.TemporaryDirectory() as temp:
            base = Path(temp)
            target = base / "skills"
            self.assertEqual(len(installer.install(target)), 10)
            self.assertTrue((target / "get-started/SKILL.md").exists())
            with self.assertRaises(ValueError):
                installer.install(target)
            output = base / "release.zip"
            package.build(output)
            import zipfile
            with zipfile.ZipFile(output) as z:
                names = z.namelist()
                self.assertIn("plugin.json", names)
                self.assertIn("skills/get-started/SKILL.md", names)
                self.assertFalse(any("career-data" in x or x.startswith("tests/") for x in names))


if __name__ == "__main__":
    unittest.main()
