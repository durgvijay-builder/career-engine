"""Local, single-writer career records. Standard library only; never uses the network."""
from __future__ import annotations

import argparse
from contextlib import contextmanager
from datetime import date, datetime, timezone
import json
from pathlib import Path
import re
import shutil
import sys
from urllib.parse import parse_qsl, urlencode, urlsplit, urlunsplit
import zipfile

ROOT = Path(__file__).resolve().parents[1]
STATES = {"missing", "in_progress", "draft", "verified", "needs_update"}
BASES = {"user_confirmed", "source_verified", "inference"}


def now():
    return datetime.now(timezone.utc).isoformat(timespec="seconds")


def read_json(path):
    return json.loads(Path(path).read_text(encoding="utf-8"))


def checklist():
    return read_json(ROOT / "references" / "checklist.json")


def specifications():
    return {item["id"]: item for module in checklist() for item in module["items"]}


def fresh():
    return {"schema_version": 2, "revision": 0, "facts": {}, "jobs": {},
            "items": {i["id"]: {"state": "missing", "dependencies": [], "note": "", "reviewed_at": None}
                      for m in checklist() for i in m["items"]}, "history": []}


def valid_id(value):
    if not isinstance(value, str) or not re.fullmatch(r"[a-z0-9][a-z0-9_.-]{0,79}", value):
        raise ValueError("IDs must be 1-80 lowercase letters, numbers, dots, underscores or hyphens")


def nonempty(value, label):
    if not isinstance(value, str) or not value.strip():
        raise ValueError(f"{label} must be nonempty text")


def validate(state):
    if state.get("schema_version") != 2:
        raise ValueError("Unsupported state schema; do not overwrite it")
    if set(state["items"]) != set(fresh()["items"]):
        raise ValueError("Checklist differs from version 1")
    for fid, fact in state["facts"].items():
        valid_id(fid)
        nonempty(fact["value"], "value")
        nonempty(fact["source"], "source")
        valid_id(fact["kind"])
        if fact["status"] not in STATES or fact["basis"] not in BASES:
            raise ValueError("Invalid fact status or basis")
        if fact.get("deleted") and fact["status"] == "verified":
            raise ValueError("Deleted facts cannot be verified")
        if fact["status"] == "verified" and fact["basis"] == "inference":
            raise ValueError("Inference cannot be verified")
    specs = specifications()
    for iid, item in state["items"].items():
        if item["state"] not in STATES:
            raise ValueError("Invalid item state")
        for fid in item["dependencies"]:
            if fid not in state["facts"]:
                raise ValueError(f"Unknown dependency {fid}")
            if item["state"] == "verified" and (state["facts"][fid]["status"] != "verified" or state["facts"][fid].get("deleted")):
                raise ValueError("Verified item depends on unverified fact")
        if item["state"] == "verified":
            if not item["note"].strip() or not item["reviewed_at"]:
                raise ValueError("Verification requires a dated review note")
            kinds = {state["facts"][fid]["kind"] for fid in item["dependencies"]}
            missing = set(specs[iid]["required_kinds"]) - kinds
            if missing:
                raise ValueError(f"{iid} lacks verified evidence categories: {', '.join(sorted(missing))}")


def migrate_v1(state):
    """Preserve old facts and history; old completion claims need a new review."""
    if state.get("schema_version") != 1:
        return state
    for fact in state["facts"].values():
        fact.setdefault("kind", "general")
    for iid, item in state["items"].items():
        if item["state"] == "verified":
            before = item.copy()
            item["state"] = "needs_update"
            item["reviewed_at"] = None
            record(state, "migration_recheck", iid, before, item.copy())
    state["schema_version"] = 2
    return state


def load_state(directory):
    state = read_json(directory / "state.json")
    if state.get("schema_version") == 1:
        state = migrate_v1(state)
        save(directory, state)
    validate(state)
    return state


def record(state, kind, identifier, before, after):
    state["revision"] += 1
    state["history"].append({"revision": state["revision"], "at": now(), "kind": kind,
                             "id": identifier, "before": before, "after": after})


def set_fact(state, fid, value, source, basis="inference", verified=False, kind=None):
    valid_id(fid)
    nonempty(value, "value")
    nonempty(source, "source")
    before = state["facts"].get(fid)
    kind = kind if kind is not None else (before["kind"] if before else "general")
    valid_id(kind)
    if basis not in BASES or (verified and basis == "inference"):
        raise ValueError("Verification requires user confirmation or inspected source evidence")
    after = {"value": value, "source": source, "basis": basis, "kind": kind,
             "status": "verified" if verified else "draft", "checked_at": now(),
             "revision": (before["revision"] + 1) if before else 1, "deleted": False}
    state["facts"][fid] = after
    record(state, "fact", fid, before, after.copy())
    # Any edit can change evidence or certainty, even if the display value is identical.
    for iid, item in state["items"].items():
        if fid in item["dependencies"]:
            old = item.copy()
            item.update(state="needs_update", reviewed_at=None)
            record(state, "invalidate", iid, old, item.copy())


def delete_fact(state, fid, source, reason=""):
    valid_id(fid)
    nonempty(source, "source")
    if fid not in state["facts"]:
        raise ValueError("Unknown fact")
    before = state["facts"][fid]
    if before.get("deleted"):
        raise ValueError("Fact is already deleted")
    after = before.copy()
    after.update(status="needs_update", source=source, checked_at=now(),
                 revision=before["revision"] + 1, deleted=True)
    if reason:
        nonempty(reason, "reason")
        after["delete_reason"] = reason
    state["facts"][fid] = after
    record(state, "delete_fact", fid, before, after.copy())
    for iid, item in state["items"].items():
        if fid in item["dependencies"]:
            old = item.copy()
            item.update(state="needs_update", reviewed_at=None)
            record(state, "invalidate", iid, old, item.copy())


def set_item(state, iid, status, dependencies, note):
    if iid not in state["items"] or status not in STATES:
        raise ValueError("Unknown checklist item or state")
    if len(dependencies) != len(set(dependencies)):
        raise ValueError("Duplicate dependency")
    if any(x not in state["facts"] for x in dependencies):
        raise ValueError("Unknown fact dependency")
    if status == "verified":
        nonempty(note, "Review note describing the rule check")
        if not dependencies or any(state["facts"][x]["status"] != "verified" or state["facts"][x].get("deleted") for x in dependencies):
            raise ValueError("Verified items require verified fact dependencies")
        missing = set(specifications()[iid]["required_kinds"]) - {state["facts"][x]["kind"] for x in dependencies}
        if missing:
            raise ValueError(f"{iid} lacks verified evidence categories: {', '.join(sorted(missing))}")
    before = state["items"][iid].copy()
    after = {"state": status, "dependencies": dependencies, "note": note,
             "reviewed_at": now() if status == "verified" else None}
    state["items"][iid] = after
    record(state, "item", iid, before, after.copy())


def canonical_url(url):
    p = urlsplit(url)
    if p.scheme not in {"https", "http"} or not p.hostname or p.username or p.password:
        raise ValueError("Job URL must be HTTP(S), with no embedded credentials")
    query = [(k, v) for k, v in parse_qsl(p.query, keep_blank_values=True)
             if not k.lower().startswith("utm_") and k.lower() not in {"gclid", "fbclid"}]
    return urlunsplit((p.scheme.lower(), p.netloc.lower(), p.path or "/", urlencode(sorted(query)), ""))


def set_job(state, job):
    allowed = {"company", "title", "url", "checked_on", "status", "check_evidence", "salary", "deadline", "location", "requisition_id", "next_action", "follow_up_on", "application_status", "submission_evidence"}
    if set(job) - allowed:
        raise ValueError("Unknown job fields")
    for key in ("company", "title", "url", "checked_on", "status", "check_evidence"):
        nonempty(job.get(key), key)
    checked = date.fromisoformat(job["checked_on"])
    if checked > date.today():
        raise ValueError("A listing cannot have a future check date")
    if job["status"] not in {"open", "closed", "blocked", "unknown"}:
        raise ValueError("Invalid listing status")
    job = job.copy()
    job["url"] = canonical_url(job["url"])
    rid = job.get("requisition_id")
    url_matches = [(k, j) for k, j in state["jobs"].items() if j["url"] == job["url"]]
    if rid:
        jid = next((k for k, j in url_matches if j.get("requisition_id") == rid), None)
        if jid is None:
            jid = next((k for k, j in url_matches if not j.get("requisition_id")), None)
    else:
        if len(url_matches) > 1:
            raise ValueError("Several jobs share this URL; supply requisition_id for the recheck")
        jid = url_matches[0][0] if url_matches else None
    if jid is None and job.get("requisition_id"):
        jid = next((k for k, j in state["jobs"].items()
                    if j["company"].casefold() == job["company"].casefold()
                    and j.get("requisition_id") == job["requisition_id"]), None)
    if jid is None:
        jid = f"job-{len(state['jobs']) + 1}"
    before = state["jobs"].get(jid)
    for key in ("salary", "deadline", "location", "requisition_id", "next_action", "follow_up_on"):
        job.setdefault(key, before.get(key) if before else None)
    for key in ("deadline", "follow_up_on"):
        if job[key] is not None:
            date.fromisoformat(job[key])
    if before:
        job.setdefault("application_status", before["application_status"])
        job.setdefault("submission_evidence", before.get("submission_evidence"))
    else:
        job.setdefault("application_status", "discovered")
        job.setdefault("submission_evidence", None)
    if job["application_status"] not in {"discovered", "draft", "prepared", "submitted", "interview", "rejected", "withdrawn", "offer"}:
        raise ValueError("Invalid application status")
    if job["application_status"] in {"submitted", "interview", "rejected", "withdrawn", "offer"}:
        nonempty(job["submission_evidence"], "submission_evidence for application status")
    state["jobs"][jid] = job
    record(state, "job", jid, before, job.copy())
    return jid


def job_freshness(job, today=None):
    today = today or date.today()
    if job["status"] != "open":
        return job["status"]
    if job.get("deadline") and date.fromisoformat(job["deadline"]) < today:
        return "deadline_passed"
    # Seven days is a local review policy, not a claim that listings last seven days.
    if (today - date.fromisoformat(job["checked_on"])).days >= 7:
        return "needs_recheck"
    return "open_at_last_check"


def progress(state):
    return [(m["name"], sum(state["items"][i["id"]]["state"] == "verified" for i in m["items"]), len(m["items"])) for m in checklist()]


def safe_text(value):
    return str(value).replace("\n", " ").replace("|", "\\|")


def progress_md(state):
    lines = ["# Career progress", f"", f"Generated from state.json revision {state['revision']}. Do not edit this view.", ""]
    for module in checklist():
        count = sum(state["items"][i["id"]]["state"] == "verified" for i in module["items"])
        lines += [f"## {module['name']}: {count} of {len(module['items'])} verified", ""]
        for spec in module["items"]:
            item = state["items"][spec["id"]]
            lines += [f"- {spec['id']} — {item['state']}: {spec['label']}", f"  - Verify: {spec['rule']}"]
            if item["note"]:
                lines.append(f"  - Review/note: {safe_text(item['note'])}")
        lines.append("")
    if state["jobs"]:
        lines += ["## Opportunity checks", ""]
        for jid, job in state["jobs"].items():
            lines.append(f"- {jid}: {safe_text(job['company'])} / {safe_text(job['title'])} — {job_freshness(job)}; salary: {safe_text(job['salary']) if job['salary'] is not None else 'not stated'}; deadline: {job['deadline'] or 'not stated'}")
    return "\n".join(lines) + "\n"


def evidence_md(state):
    lines = ["# Evidence bank", "", f"Generated from state.json revision {state['revision']}. Do not edit this view.", "",
             "| ID | Value | Kind | Status / basis | Source | Revision |", "| --- | --- | --- | --- | --- | --- |"]
    for fid, f in state["facts"].items():
        status = "deleted" if f.get("deleted") else f["status"]
        lines.append(f"| {fid} | {safe_text(f['value'])} | {f['kind']} | {status} / {f['basis']} | {safe_text(f['source'])} | {f['revision']} |")
    return "\n".join(lines) + "\n"


def atomic_text(path, text):
    tmp = path.with_name(path.name + ".tmp")
    try:
        tmp.write_text(text, encoding="utf-8")
        tmp.replace(path)
    finally:
        tmp.unlink(missing_ok=True)


@contextmanager
def locked(directory):
    directory.mkdir(parents=True, exist_ok=True)
    lock = directory / ".engine.lock"
    try:
        handle = lock.open("x", encoding="utf-8")
    except FileExistsError:
        raise ValueError("Record directory is locked. If a prior process crashed, confirm it has stopped before removing .engine.lock")
    try:
        handle.write(now())
        handle.close()
        yield
    finally:
        lock.unlink(missing_ok=True)


def render(directory, state):
    atomic_text(directory / "progress.md", progress_md(state))
    atomic_text(directory / "evidence.md", evidence_md(state))


def save(directory, state):
    validate(state)
    # JSON commits first. A crashed Markdown refresh is recoverable with status/render.
    atomic_text(directory / "state.json", json.dumps(state, ensure_ascii=False, indent=2) + "\n")
    render(directory, state)


def init(directory):
    if (directory / "state.json").exists():
        state = load_state(directory)
        render(directory, state)
        return state
    if any(directory.iterdir()):
        if any(p.name != ".engine.lock" for p in directory.iterdir()):
            raise ValueError("Refusing to initialize a nonempty directory without state.json")
    for template in (ROOT / "templates").glob("*.md"):
        shutil.copyfile(template, directory / template.name)
    state = fresh()
    save(directory, state)
    return state


RECORD_SUFFIXES = {".md", ".json", ".pdf", ".docx", ".txt"}


def template_names():
    return {p.name for p in (ROOT / "templates").glob("*.md")}


def allowed_record_member(name):
    path = Path(name)
    posix = path.as_posix()
    if path.is_absolute() or ".." in path.parts or posix.startswith("/") or "\\" in name:
        return False
    if posix in {"state.json", "progress.md", "evidence.md"} or posix in template_names():
        return True
    return path.parts[0] in {"drafts", "applications"} and len(path.parts) > 1 and path.suffix.lower() in RECORD_SUFFIXES and not posix.endswith("/")


def export_records(directory, output):
    if output.exists():
        raise ValueError("Export destination already exists")
    if output.resolve().is_relative_to(directory.resolve()):
        raise ValueError("Export must be outside the private record directory")
    # Only declared records and explicit draft subdirectory; never arbitrary hidden files.
    candidates = [directory / "state.json", directory / "progress.md", directory / "evidence.md"]
    candidates += [directory / p.name for p in (ROOT / "templates").glob("*.md")]
    for folder in ("drafts", "applications"):
        source = directory / folder
        if source.exists():
            candidates += [p for p in source.rglob("*") if p.is_file() and not any(part.startswith(".") for part in p.relative_to(source).parts)]
    for p in candidates:
        if p.exists() and not allowed_record_member(p.relative_to(directory).as_posix()):
            raise ValueError(f"Export cannot include record file: {p}; move or remove it before exporting")
        if not p.resolve().is_relative_to(directory.resolve()) or p.is_symlink():
            raise ValueError("Export refuses symlinks or paths outside the record directory")
    output.parent.mkdir(parents=True, exist_ok=True)
    with zipfile.ZipFile(output, "x", zipfile.ZIP_DEFLATED) as z:
        for p in candidates:
            if p.exists():
                z.write(p, p.relative_to(directory).as_posix())


def import_records(directory, archive, overwrite=False):
    archive = Path(archive)
    if not archive.is_file() or archive.is_symlink():
        raise ValueError("Import archive must be an existing ZIP file")
    directory = Path(directory)
    directory.mkdir(parents=True, exist_ok=True)
    existing = (directory / "state.json").exists() or any(p.name != ".engine.lock" for p in directory.iterdir())
    if existing and not overwrite:
        raise ValueError("Refusing to import over existing records; pass --overwrite after making a backup")
    backup = None
    if existing:
        stamp = datetime.now(timezone.utc).strftime("%Y%m%dT%H%M%SZ")
        backup = directory.parent / f"{directory.name}.backup-{stamp}"
        if backup.exists():
            raise ValueError("Backup destination already exists")
        shutil.copytree(directory, backup, ignore=shutil.ignore_patterns(".engine.lock"))
    try:
        with zipfile.ZipFile(archive) as z:
            members = z.infolist()
            if not members:
                raise ValueError("Import archive is empty")
            names = []
            for info in members:
                name = info.filename.replace("\\", "/")
                if name.endswith("/"):
                    folder = name.rstrip("/")
                    if folder not in {"drafts", "applications"} and not any(folder.startswith(prefix + "/") for prefix in ("drafts", "applications")):
                        raise ValueError(f"Import refuses unexpected directory: {info.filename}")
                    continue
                if info.flag_bits & 0x1:
                    raise ValueError("Import refuses encrypted ZIP members")
                if info.is_dir() or name.startswith("/") or ".." in Path(name).parts:
                    raise ValueError("Import refuses zip-slip or unsafe paths")
                dest = (directory / name).resolve()
                if not dest.is_relative_to(directory.resolve()):
                    raise ValueError("Import refuses zip-slip or unsafe paths")
                if not allowed_record_member(name):
                    raise ValueError(f"Import refuses unexpected archive member: {name}")
                names.append(name)
            if "state.json" not in names:
                raise ValueError("Import archive must contain state.json")
            if existing:
                saved_files = {p.relative_to(directory).as_posix()
                               for folder in ("drafts", "applications")
                               for p in (directory / folder).rglob("*")
                               if p.is_file() and not any(part.startswith(".") for part in p.relative_to(directory / folder).parts)}
                missing_files = saved_files - set(names)
                if missing_files:
                    raise ValueError("Import archive omits existing drafts or applications: "
                                     + ", ".join(sorted(missing_files)))
            if existing:
                for path in list(directory.iterdir()):
                    if path.name == ".engine.lock":
                        continue
                    if path.is_dir():
                        shutil.rmtree(path)
                    else:
                        path.unlink()
            for name in names:
                dest = directory / name
                dest.parent.mkdir(parents=True, exist_ok=True)
                dest.write_bytes(z.read(name))
        state = load_state(directory)
        render(directory, state)
        return state, backup
    except Exception:
        for path in list(directory.iterdir()):
            if path.name == ".engine.lock":
                continue
            if path.is_dir():
                shutil.rmtree(path)
            else:
                path.unlink()
        if backup and backup.exists():
            for path in backup.iterdir():
                target = directory / path.name
                if path.is_dir():
                    shutil.copytree(path, target)
                else:
                    shutil.copyfile(path, target)
        raise


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--data", type=Path, required=True, help="Private career directory (never the plugin source)")
    commands = parser.add_subparsers(dest="command", required=True)
    for name in ("init", "status", "render", "validate"):
        commands.add_parser(name)
    p = commands.add_parser("fact")
    p.add_argument("id")
    p.add_argument("--value", required=True)
    p.add_argument("--source", required=True)
    p.add_argument("--basis", choices=sorted(BASES), default="inference")
    p.add_argument("--kind", help="Evidence category from checklist.json; corrections keep the previous kind")
    p.add_argument("--verified", action="store_true", help="Attest that the stated verification actually occurred")
    p = commands.add_parser("item")
    p.add_argument("id")
    p.add_argument("state", choices=sorted(STATES))
    p.add_argument("--depends", nargs="*", default=[])
    p.add_argument("--note", default="")
    p = commands.add_parser("job")
    p.add_argument("--input", type=Path, required=True)
    p = commands.add_parser("export")
    p.add_argument("--output", type=Path, required=True)
    p = commands.add_parser("delete-fact")
    p.add_argument("id")
    p.add_argument("--source", required=True)
    p.add_argument("--reason", default="")
    p = commands.add_parser("import")
    p.add_argument("--input", type=Path, required=True)
    p.add_argument("--overwrite", action="store_true", help="Replace existing records after writing a sibling backup")
    args = parser.parse_args(argv)
    directory = args.data.expanduser().resolve()
    repo = ROOT.parents[1]
    if not (repo / "plugin.json").is_file():
        repo = ROOT
    if directory == repo or directory.is_relative_to(repo):
        parser.error("Choose a private data directory outside the repository")
    try:
        with locked(directory):
            if args.command == "init":
                init(directory)
            elif args.command == "import":
                state, backup = import_records(directory, args.input, args.overwrite)
                message = f"Imported private records: {directory}"
                if backup:
                    message += f" (backup: {backup})"
                print(message)
            else:
                state = load_state(directory)
                if args.command == "fact":
                    set_fact(state, args.id, args.value, args.source, args.basis, args.verified, args.kind)
                    save(directory, state)
                elif args.command == "delete-fact":
                    delete_fact(state, args.id, args.source, args.reason)
                    save(directory, state)
                elif args.command == "item":
                    set_item(state, args.id, args.state, args.depends, args.note)
                    save(directory, state)
                elif args.command == "job":
                    print(set_job(state, read_json(args.input)))
                    save(directory, state)
                elif args.command == "export":
                    render(directory, state)
                    export_records(directory, args.output)
                    print(f"Exported private records (including history): {args.output}")
                elif args.command in {"status", "render"}:
                    render(directory, state)
                    output = progress_md(state)
                    encoding = sys.stdout.encoding or "utf-8"
                    print(output.encode(encoding, errors="backslashreplace").decode(encoding))
                else:
                    if (directory / "progress.md").read_text(encoding="utf-8") != progress_md(state) or (directory / "evidence.md").read_text(encoding="utf-8") != evidence_md(state):
                        raise ValueError("Generated views are stale; run render")
                    print("State and generated views are consistent")
    except (OSError, ValueError, KeyError, TypeError) as exc:
        parser.exit(2, f"Career Engine: {exc}\n")


if __name__ == "__main__":
    main()
