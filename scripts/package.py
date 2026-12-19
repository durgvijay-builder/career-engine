"""Validate and package only public plugin content. No third-party dependencies."""
import argparse
import json
from pathlib import Path
import re
import xml.etree.ElementTree as ET
import zipfile

ROOT = Path(__file__).resolve().parents[1]
FILES = {"plugin.json", ".claude-plugin/plugin.json", "LICENSE", "README.md", "CONTRIBUTING.md", "THIRD_PARTY.md"}
TREES = ("skills", "assets", "docs", "examples", "scripts", "tests")
REQUIRED_ZIP_FILES = {"plugin.json", "README.md", "LICENSE", "assets/icon.svg",
                      "scripts/package.py", "scripts/install_skills.py", "tests/test_engine.py",
                      "skills/career-record/scripts/engine.py",
                      "skills/career-record/references/checklist.json",
                      "skills/social-writing/scripts/check_post_length.py"}
CLAUDE_REQUIRED_FILES = {".claude-plugin/plugin.json", "skills/get-started/SKILL.md",
                         "skills/career-record/references/record-contract.md",
                         "skills/social-writing/scripts/check_post_length.py"}


def public_files(root=ROOT):
    files = [root / name for name in FILES]
    for tree in TREES:
        files += [p for p in (root / tree).rglob("*") if p.is_file() and p.suffix in {".md", ".json", ".py", ".svg"} and "__pycache__" not in p.parts]
    for p in files:
        if not p.is_file() or p.is_symlink() or not p.resolve().is_relative_to(root.resolve()):
            raise ValueError(f"Missing or unsafe public file: {p}")
    return sorted(files)


def validate_package(root=ROOT):
    manifest = json.loads((root / "plugin.json").read_text(encoding="utf-8"))
    allowed = {"$schema", "name", "version", "description", "author", "homepage", "repository", "license", "keywords", "extensions"}
    if set(manifest) - allowed or manifest["$schema"] != "https://agent-plugins.org/schemas/1.0.0/plugin.schema.json":
        raise ValueError("Portable manifest schema/fields invalid")
    if not re.fullmatch(r"[a-z0-9]+(?:-[a-z0-9]+)*", manifest["name"]):
        raise ValueError("Invalid package name")
    ext = manifest["extensions"]["com.openai"]
    interface = ext["interface"]
    prompts = interface["defaultPrompt"]
    if isinstance(prompts, str):
        prompts = [prompts]
    if not 1 <= len(prompts) <= 3 or len(set(prompts)) != len(prompts) or any(not 1 <= len(p) <= 128 or "@" in p for p in prompts):
        raise ValueError("Starter prompts exceed official constraints")
    for key, limit in (("displayName", 30), ("shortDescription", 30), ("longDescription", 4000), ("developerName", 80)):
        if not 1 <= len(interface[key]) <= limit:
            raise ValueError(f"Invalid {key} length")
    for value in (ext["onboardingSkill"], interface["logo"], interface["composerIcon"]):
        path = root / value
        if not value.startswith("./") or not path.is_file() or not path.resolve().is_relative_to(root.resolve()):
            raise ValueError("Invalid manifest resource path")
    for key in ("logo", "composerIcon"):
        path = root / interface[key]
        svg = ET.parse(path).getroot()
        width, height = float(svg.attrib["width"]), float(svg.attrib["height"])
        if width != height or width < 48 or path.stat().st_size > 5 * 1024 * 1024:
            raise ValueError("Icon dimensions/size invalid")
        if any(e.tag.split('}')[-1] in {"script", "foreignObject", "image"} for e in svg.iter()):
            raise ValueError("Unexpected active/external SVG content")
    color = interface["brandColor"]
    rgb = [int(color[i:i+2], 16) / 255 for i in (1, 3, 5)]
    linear = [x / 12.92 if x <= 0.04045 else ((x + 0.055) / 1.055) ** 2.4 for x in rgb]
    luminance = sum(a*b for a,b in zip(linear, (0.2126, 0.7152, 0.0722)))
    if 1.05 / (luminance + 0.05) < 2:
        raise ValueError("Brand color contrast is below 2:1")
    skills = list((root / "skills").glob("*/SKILL.md"))
    for path in skills:
        text = path.read_text(encoding="utf-8")
        header = text.split("---", 2)[1]
        if f"name: {path.parent.name}\n" not in header or "description: " not in header:
            raise ValueError(f"Invalid skill metadata: {path}")
        for target in re.findall(r"\]\(([^)]+)\)", text):
            if "://" not in target and not (path.parent / target).exists():
                raise ValueError(f"Broken skill reference: {target}")
    files = {p.relative_to(root).as_posix() for p in public_files(root)}
    if not REQUIRED_ZIP_FILES <= files:
        raise ValueError("Release ZIP lacks files required by installation instructions")
    if len(skills) != 10 or any(f"skills/{p.parent.name}/SKILL.md" not in files for p in skills):
        raise ValueError("Release must contain all ten complete skills")
    return {"skills": len(skills), "starter_characters": [len(x) for x in prompts], "icon": "256x256 SVG", "scope": "local checks; not official dashboard certification"}


def build(output, root=ROOT):
    validate_package(root)
    output.parent.mkdir(parents=True, exist_ok=True)
    if output.exists():
        raise ValueError("Output exists; choose a new release filename")
    with zipfile.ZipFile(output, "x", zipfile.ZIP_DEFLATED) as z:
        for p in public_files(root):
            z.write(p, p.relative_to(root).as_posix())
    with zipfile.ZipFile(output) as z:
        if not REQUIRED_ZIP_FILES <= set(z.namelist()):
            raise ValueError("Generated ZIP is incomplete")


def build_claude(output, root=ROOT):
    """Create an upload archive with Claude's manifest and the complete sibling skills."""
    validate_package(root)
    output.parent.mkdir(parents=True, exist_ok=True)
    if output.exists():
        raise ValueError("Output exists; choose a new release filename")
    files = [p for p in public_files(root)
             if p.relative_to(root).as_posix() in {".claude-plugin/plugin.json", "LICENSE", "README.md"}
             or p.relative_to(root).parts[0] == "skills"]
    with zipfile.ZipFile(output, "x", zipfile.ZIP_DEFLATED) as z:
        for p in files:
            z.write(p, p.relative_to(root).as_posix())
    with zipfile.ZipFile(output) as z:
        names = set(z.namelist())
        if not CLAUDE_REQUIRED_FILES <= names or len([n for n in names if re.fullmatch(r"skills/[^/]+/SKILL.md", n)]) != 10:
            raise ValueError("Generated Claude ZIP is incomplete")



if __name__ == "__main__":
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--output", type=Path, help="ChatGPT/OpenAI plugin ZIP")
    p.add_argument("--claude-output", type=Path, help="Claude plugin ZIP")
    args = p.parse_args()
    print(json.dumps(validate_package(), indent=2))
    if args.output:
        build(args.output)
        print(args.output)
    if args.claude_output:
        build_claude(args.claude_output)
        print(args.claude_output)
