import importlib.util
import json
from pathlib import Path
import posixpath
import re
import shutil
import tempfile
import unittest
from datetime import date, timedelta
import zipfile
import io
import os
from unittest.mock import patch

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
social_spec = importlib.util.spec_from_file_location("social_length", ROOT / "skills/social-writing/scripts/check_post_length.py")
social_length = importlib.util.module_from_spec(social_spec)
social_spec.loader.exec_module(social_length)


class RecordFlow(unittest.TestCase):
    def test_shared_careers_url_keeps_distinct_requisitions(self):
        state = engine.fresh()
        base = {"company":"Acme", "url":"https://example.com/careers",
                "checked_on":date.today().isoformat(), "status":"open", "check_evidence":"listing"}
        first = engine.set_job(state, {**base, "title":"Backend", "requisition_id":"R1"})
        second = engine.set_job(state, {**base, "title":"Frontend", "requisition_id":"R2"})
        self.assertNotEqual(first, second)
        self.assertEqual(len(state["jobs"]), 2)
        self.assertEqual(state["jobs"][first]["title"], "Backend")
        with self.assertRaisesRegex(ValueError, "requisition_id"):
            engine.set_job(state, {**base, "title":"Unknown"})

    def test_installed_skill_allows_home_records(self):
        with tempfile.TemporaryDirectory() as temp:
            home = Path(temp)
            installed = home / "skills" / "career-record"
            shutil.copytree(engine.ROOT, installed)
            with patch.object(engine, "ROOT", installed), patch.dict(os.environ, {"HOME":str(home), "USERPROFILE":str(home)}):
                with patch("sys.stdout", new_callable=io.StringIO):
                    engine.main(["--data", "~/Documents/CareerEngine", "init"])
            self.assertTrue((home / "Documents" / "CareerEngine" / "state.json").exists())

    def test_hidden_system_file_does_not_block_export(self):
        with tempfile.TemporaryDirectory() as temp:
            base = Path(temp); records = base / "records"; records.mkdir(); engine.init(records)
            applications = records / "applications"; applications.mkdir()
            (applications / ".DS_Store").write_bytes(b"metadata")
            (applications / "acme-resume.md").write_text("draft", encoding="utf-8")
            archive = base / "records.zip"
            engine.export_records(records, archive)
            with zipfile.ZipFile(archive) as z:
                self.assertIn("applications/acme-resume.md", z.namelist())
                self.assertNotIn("applications/.DS_Store", z.namelist())
            engine.import_records(records, archive, overwrite=True)
            self.assertTrue((records / "applications" / "acme-resume.md").exists())

    def test_export_preserves_application_files(self):
        with tempfile.TemporaryDirectory() as temp:
            base = Path(temp); source = base / "source"; source.mkdir(); engine.init(source)
            application = source / "applications" / "acme-resume.md"
            application.parent.mkdir(); application.write_text("Private draft", encoding="utf-8")
            archive = base / "records.zip"
            engine.export_records(source, archive)
            with zipfile.ZipFile(archive) as z:
                self.assertEqual(z.read("applications/acme-resume.md"), b"Private draft")
            target = base / "target"; target.mkdir(); engine.init(target)
            engine.import_records(target, archive, overwrite=True)
            self.assertEqual((target / "applications/acme-resume.md").read_text(encoding="utf-8"), "Private draft")
            old_archive = base / "old.zip"
            with zipfile.ZipFile(archive) as src, zipfile.ZipFile(old_archive, "w") as dst:
                for name in src.namelist():
                    if name != "applications/acme-resume.md":
                        dst.writestr(name, src.read(name))
            target = base / "old-target"; target.mkdir(); engine.init(target)
            current_application = target / "applications" / "acme-resume.md"
            current_application.parent.mkdir(); current_application.write_text("Private draft", encoding="utf-8")
            with self.assertRaisesRegex(ValueError, "omits existing"):
                engine.import_records(target, old_archive, overwrite=True)
            self.assertEqual((target / "applications/acme-resume.md").read_text(encoding="utf-8"), "Private draft")

    def test_job_recheck_keeps_details_and_identity(self):
        state = engine.fresh(); today = date.today().isoformat()
        job = {"company":"Acme", "title":"Analyst", "url":"https://example.com/jobs/1",
               "checked_on":today, "status":"open", "check_evidence":"listing", "requisition_id":"A1",
               "salary":"$60k", "deadline":today, "next_action":"Apply"}
        first = engine.set_job(state, job)
        second = engine.set_job(state, {k:v for k,v in job.items() if k not in {"requisition_id","salary","deadline","next_action"}})
        self.assertEqual(first, second)
        self.assertEqual(len(state["jobs"]), 1)
        self.assertEqual(state["jobs"][first]["salary"], "$60k")
        self.assertEqual(state["jobs"][first]["deadline"], today)
        self.assertEqual(state["jobs"][first]["next_action"], "Apply")
        self.assertEqual(state["jobs"][first]["requisition_id"], "A1")

    def test_fact_correction_keeps_kind(self):
        state=engine.fresh()
        engine.set_fact(state,"role","Analyst","user",kind="target_role")
        engine.set_fact(state,"role","Data analyst","user")
        self.assertEqual(state["facts"]["role"]["kind"],"target_role")

    def test_data_path_expands_home_and_refuses_repo(self):
        with tempfile.TemporaryDirectory() as temp:
            base=Path(temp)
            with patch.dict(os.environ,{"USERPROFILE":str(base),"HOME":str(base)}):
                with patch("sys.stdout",new_callable=io.StringIO):
                    engine.main(["--data","~/CareerEngine","init"])
            self.assertTrue((base/"CareerEngine"/"state.json").exists())
            with patch("sys.stderr",new_callable=io.StringIO):
                with self.assertRaises(SystemExit):
                    engine.main(["--data",str(ROOT/"career-data"),"init"])

    def test_status_survives_cp1252_console(self):
        with tempfile.TemporaryDirectory() as temp:
            directory=Path(temp)/"records"; directory.mkdir(); engine.init(directory)
            state=engine.load_state(directory)
            engine.set_job(state,{"company":"कंपनी", "title":"Analyst", "url":"https://example.com/1",
                                  "checked_on":date.today().isoformat(),"status":"open","check_evidence":"listing"})
            engine.save(directory,state)
            stream=io.TextIOWrapper(io.BytesIO(),encoding="cp1252",errors="strict")
            with patch("sys.stdout",stream): engine.main(["--data",str(directory),"status"])

    def test_long_x_link_counts_as_23(self):
        link="https://example.com/"+"a"*300
        self.assertEqual(social_length.check("See "+link,"x")["characters"],27)

    def test_social_post_limits_include_links_numbering_and_user_word_cap(self):
        self.assertTrue(social_length.check("A" * 280, "x")["within_limit"])
        self.assertFalse(social_length.check("A" * 281, "x")["within_limit"])
        self.assertEqual(social_length.check("1/2 https://t.co/x", "x")["characters"], 27)
        self.assertEqual(social_length.check("🧪", "linkedin")["characters"], 2)
        self.assertTrue(social_length.check("A" * 3000, "linkedin")["within_limit"])
        self.assertFalse(social_length.check("A" * 3001, "linkedin")["within_limit"])
        self.assertFalse(social_length.check("one two three", "linkedin", max_words=2)["within_limit"])

    def test_every_checklist_item_has_distinct_evidence_categories(self):
        items = [item for module in engine.checklist() for item in module["items"]]
        self.assertEqual(len(items), 23)
        for item in items:
            kinds = item["required_kinds"]
            self.assertGreaterEqual(len(kinds), 2, item["id"])
            self.assertEqual(len(kinds), len(set(kinds)), item["id"])
            self.assertTrue(item["rule"].strip(), item["id"])

    def test_new_resume_and_correction(self):
        with tempfile.TemporaryDirectory() as temp:
            directory = Path(temp)
            state = engine.init(directory)
            self.assertEqual(engine.progress(state)[0], ("Career foundation", 0, 6))
            self.assertEqual(len(list(directory.glob("*.md"))), 10)
            engine.set_fact(state, "education", "BSc Computer Science", "imported fictional resume", kind="education")
            with self.assertRaises(ValueError):
                engine.set_item(state, "foundation.identity", "verified", ["education"], "Looks accurate")
            self.assertEqual(state["items"]["foundation.identity"]["state"], "missing")
            engine.set_fact(state, "education", "BSc Computer Science", "fictional user confirmed", "user_confirmed", True, "education")
            with self.assertRaisesRegex(ValueError, "lacks verified evidence categories"):
                engine.set_item(state, "foundation.identity", "verified", ["education"], "User reviewed education")
            claims = [
                ("name", "Avery Chen", "identity"),
                ("graduation", "Expected June 2027", "education_dates"),
                ("location", "City not disclosed", "location"),
                ("contact", "Email shared only with applications", "contact_decision"),
            ]
            for fid, value, kind in claims:
                engine.set_fact(state, fid, value, "fictional user confirmation", "user_confirmed", True, kind)
            dependencies = ["education"] + [fid for fid, _, _ in claims]
            engine.set_item(state, "foundation.identity", "verified", dependencies, "User reviewed name, education and date, location disclosure, and contact choice")
            self.assertEqual(engine.progress(state)[0], ("Career foundation", 1, 6))
            engine.set_fact(state, "graduation", "Expected June 2028", "fictional user correction", "user_confirmed", True, "education_dates")
            self.assertEqual(state["items"]["foundation.identity"]["state"], "needs_update")
            self.assertEqual(engine.progress(state)[0], ("Career foundation", 0, 6))
            self.assertEqual([h["before"]["value"] for h in state["history"] if h["kind"] == "fact" and h["id"] == "graduation" and h["before"]], ["Expected June 2027"])
            engine.save(directory, state)
            self.assertIn("0 of 6 verified", (directory / "progress.md").read_text(encoding="utf-8"))
            self.assertIn("June 2028", (directory / "evidence.md").read_text(encoding="utf-8"))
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

    def test_v1_completion_migrates_to_review_without_losing_history(self):
        with tempfile.TemporaryDirectory() as temp:
            directory = Path(temp)
            engine.init(directory)
            state = engine.fresh()
            state["schema_version"] = 1
            state["facts"]["education"] = {"value": "Fictional degree", "source": "user", "basis": "user_confirmed", "status": "verified", "checked_at": engine.now(), "revision": 1}
            state["items"]["foundation.identity"] = {"state": "verified", "dependencies": ["education"], "note": "Old review", "reviewed_at": engine.now()}
            (directory / "state.json").write_text(json.dumps(state), encoding="utf-8")
            migrated = engine.load_state(directory)
            self.assertEqual(migrated["schema_version"], 2)
            self.assertEqual(migrated["items"]["foundation.identity"]["state"], "needs_update")
            self.assertEqual(migrated["facts"]["education"]["value"], "Fictional degree")
            self.assertTrue(any(h["kind"] == "migration_recheck" for h in migrated["history"]))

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
            self.assertTrue((target / "career-record/scripts/engine.py").is_file())
            self.assertTrue((target / "career-record/references/checklist.json").is_file())
            for skill_file in target.glob("*/SKILL.md"):
                for reference in re.findall(r"\]\(([^)]+)\)", skill_file.read_text(encoding="utf-8")):
                    if "://" not in reference:
                        self.assertTrue((skill_file.parent / reference).resolve().is_file(), (skill_file, reference))
            with self.assertRaises(ValueError):
                installer.install(target)
            output = base / "release.zip"
            package.build(output)
            with zipfile.ZipFile(output) as z:
                names = set(z.namelist())
                self.assertTrue(package.REQUIRED_ZIP_FILES <= names)
                self.assertEqual(len([n for n in names if re.fullmatch(r"skills/[^/]+/SKILL.md", n)]), 10)
                self.assertIn(".claude-plugin/plugin.json", names)
                self.assertIn(".claude-plugin/marketplace.json", names)
                self.assertIn(".agents/plugins/marketplace.json", names)
                self.assertIn("gemini-extension.json", names)
                self.assertIn("assets/icon.png", names)
                self.assertIn("assets/icon.svg", names)
                for skill in [n for n in names if re.fullmatch(r"skills/[^/]+/SKILL.md", n)]:
                    for target in re.findall(r"\]\(([^)]+)\)", z.read(skill).decode("utf-8")):
                        if "://" not in target:
                            resolved = posixpath.normpath(posixpath.join(posixpath.dirname(skill), target))
                            self.assertTrue(resolved in names or any(n.startswith(resolved.rstrip("/") + "/") for n in names), (skill, target))
                self.assertFalse(any("career-data" in x or ".test-work" in x or "__pycache__" in x or x.startswith("dist/") for x in names))

    def test_claude_web_archive_has_one_manifest_and_complete_skills(self):
        with tempfile.TemporaryDirectory() as temp:
            output = Path(temp) / "claude.zip"
            package.build_claude(output)
            with zipfile.ZipFile(output) as z:
                names = set(z.namelist())
                self.assertTrue(package.CLAUDE_REQUIRED_FILES <= names)
                self.assertNotIn("plugin.json", names)
                for asset in ("banner.png", "workflow.png", "progress-preview.png"):
                    self.assertIn("assets/" + asset, names)
                self.assertEqual(len([n for n in names if re.fullmatch(r"skills/[^/]+/SKILL.md", n)]), 10)
                checked_references = 0
                for skill in [n for n in names if n.endswith(".md")]:
                    for target in re.findall(r"\]\(([^)]+)\)", z.read(skill).decode("utf-8")):
                        if "://" not in target and not target.startswith("#"):
                            target = target.split("#", 1)[0]
                            resolved = posixpath.normpath(posixpath.join(posixpath.dirname(skill), target))
                            self.assertIn(resolved, names, (skill, target))
                            checked_references += 1
                self.assertGreater(checked_references, 0)

    def test_delete_fact_tombstones_and_invalidates_dependents(self):
        state = engine.fresh()
        claims = [
            ("name", "Avery Chen", "identity"),
            ("education", "BSc Computer Science", "education"),
            ("graduation", "Expected June 2027", "education_dates"),
            ("location", "City not disclosed", "location"),
            ("contact", "Email shared only with applications", "contact_decision"),
        ]
        for fid, value, kind in claims:
            engine.set_fact(state, fid, value, "fictional user confirmation", "user_confirmed", True, kind)
        engine.set_item(state, "foundation.identity", "verified", [fid for fid, _, _ in claims], "User reviewed identity facts")
        engine.delete_fact(state, "graduation", "fictional user deletion", "Date no longer applies")
        self.assertTrue(state["facts"]["graduation"]["deleted"])
        self.assertEqual(state["facts"]["graduation"]["value"], "Expected June 2027")
        self.assertEqual(state["items"]["foundation.identity"]["state"], "needs_update")
        self.assertTrue(any(h["kind"] == "delete_fact" and h["before"]["value"] == "Expected June 2027" for h in state["history"]))
        with self.assertRaises(ValueError):
            engine.set_item(state, "foundation.identity", "verified", [fid for fid, _, _ in claims], "Retry after deletion")
        with self.assertRaises(ValueError):
            engine.delete_fact(state, "graduation", "fictional user deletion")
        self.assertIn("deleted", engine.evidence_md(state))
        engine.set_fact(state, "graduation", "Expected June 2028", "fictional user restoration", "user_confirmed", True, "education_dates")
        self.assertFalse(state["facts"]["graduation"].get("deleted"))

    def test_import_export_round_trip_and_guards(self):
        with tempfile.TemporaryDirectory() as temp:
            base = Path(temp)
            source = base / "records"
            source.mkdir()
            engine.init(source)
            state = engine.load_state(source)
            engine.set_fact(state, "role", "Junior analyst", "fictional user confirmation", "user_confirmed", True, "target_role")
            engine.save(source, state)
            archive = base / "export.zip"
            engine.export_records(source, archive)
            restored = base / "restored"
            imported, backup = engine.import_records(restored, archive)
            self.assertIsNone(backup)
            self.assertEqual(imported["facts"]["role"]["value"], "Junior analyst")
            self.assertTrue((restored / "progress.md").is_file())
            with self.assertRaisesRegex(ValueError, "overwrite"):
                engine.import_records(restored, archive)
            imported, backup = engine.import_records(restored, archive, overwrite=True)
            self.assertTrue(backup.is_dir())
            self.assertEqual(imported["facts"]["role"]["value"], "Junior analyst")
            slip = base / "slip.zip"
            with zipfile.ZipFile(slip, "w") as z:
                z.writestr("../outside.txt", "nope")
                z.writestr("state.json", (source / "state.json").read_text(encoding="utf-8"))
            with self.assertRaisesRegex(ValueError, "zip-slip|unsafe|unexpected"):
                engine.import_records(base / "slip-dest", slip)
            self.assertFalse((base / "outside.txt").exists())

    def test_manifest_consistency_and_icon_files(self):
        report = package.validate_package()
        self.assertEqual(report["icon"], "512x512 PNG and 256x256 SVG")
        plugin = json.loads((ROOT / "plugin.json").read_text(encoding="utf-8"))
        claude = json.loads((ROOT / ".claude-plugin/plugin.json").read_text(encoding="utf-8"))
        gemini = json.loads((ROOT / "gemini-extension.json").read_text(encoding="utf-8"))
        marketplace = json.loads((ROOT / ".claude-plugin/marketplace.json").read_text(encoding="utf-8"))
        codex = json.loads((ROOT / ".agents/plugins/marketplace.json").read_text(encoding="utf-8"))
        self.assertEqual(plugin["name"], claude["name"])
        self.assertEqual(plugin["version"], gemini["version"])
        self.assertEqual(plugin["description"], claude["description"])
        self.assertEqual(plugin["description"], gemini["description"])
        self.assertEqual(marketplace["plugins"][0]["source"], "./")
        self.assertEqual(codex["plugins"][0]["source"]["path"], "./")
        self.assertTrue((ROOT / "assets/icon.png").is_file())
        self.assertFalse((ROOT / "bin").exists())
        self.assertEqual(plugin["extensions"]["com.openai"]["interface"]["logo"], "./assets/icon.png")

    def test_overlong_public_subtitle_fails(self):
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            for path in package.public_files():
                dest = root / path.relative_to(ROOT)
                dest.parent.mkdir(parents=True, exist_ok=True)
                shutil.copyfile(path, dest)
            manifest = json.loads((root / "plugin.json").read_text(encoding="utf-8"))
            manifest["extensions"]["com.openai"]["interface"]["shortDescription"] = "x" * 31
            (root / "plugin.json").write_text(json.dumps(manifest), encoding="utf-8")
            with self.assertRaisesRegex(ValueError, "shortDescription"):
                package.validate_package(root)


if __name__ == "__main__":
    unittest.main()
