"""Validate and package only public plugin content. No third-party dependencies."""
import argparse
import json
from pathlib import Path
import re
import struct
import xml.etree.ElementTree as ET
import zipfile

ROOT = Path(__file__).resolve().parents[1]
FILES = {
    "plugin.json",
    ".claude-plugin/plugin.json",
    ".claude-plugin/marketplace.json",
    ".agents/plugins/marketplace.json",
    "gemini-extension.json",
    "LICENSE",
    "README.md",
    "CONTRIBUTING.md",
    "THIRD_PARTY.md",
}
TREES = ("skills", "assets", "docs", "examples", "scripts", "tests")
PUBLIC_SUFFIXES = {".md", ".json", ".py", ".svg", ".png"}
REQUIRED_ZIP_FILES = {
    "plugin.json",
    ".claude-plugin/plugin.json",
    ".claude-plugin/marketplace.json",
    ".agents/plugins/marketplace.json",
    "gemini-extension.json",
    "README.md",
    "LICENSE",
    "assets/icon.svg",
    "assets/icon.png",
    "scripts/package.py",
    "scripts/install_skills.py",
    "tests/test_engine.py",
    "skills/career-record/scripts/engine.py",
    "skills/career-record/references/checklist.json",
    "skills/social-writing/scripts/check_post_length.py",
}
CLAUDE_REQUIRED_FILES = {
    ".claude-plugin/plugin.json",
    "skills/get-started/SKILL.md",
    "skills/career-record/references/record-contract.md",
    "skills/social-writing/scripts/check_post_length.py",
}
DEFAULT_CHATGPT_ZIP = ROOT / "dist" / "career-engine-chatgpt.zip"
DEFAULT_CLAUDE_ZIP = ROOT / "dist" / "career-engine-claude.zip"


def public_files(root=ROOT):
    files = [root / name for name in FILES]
    for tree in TREES:
        files += [p for p in (root / tree).rglob("*") if p.is_file() and p.suffix in PUBLIC_SUFFIXES and "__pycache__" not in p.parts]
    for p in files:
        if not p.is_file() or p.is_symlink() or not p.resolve().is_relative_to(root.resolve()):
            raise ValueError(f"Missing or unsafe public file: {p}")
    return sorted(files)


def png_size(path):
    data = Path(path).read_bytes()
    if data[:8] != b"\x89PNG\r\n\x1a\n" or data[12:16] != b"IHDR":
        raise ValueError(f"Invalid PNG icon: {path}")
    width, height = struct.unpack(">II", data[16:24])
    return width, height


def load_json(path):
    try:
        return json.loads(Path(path).read_text(encoding="utf-8"))
    except json.JSONDecodeError as exc:
        raise ValueError(f"Invalid JSON: {path}") from exc


def validate_svg_icon(path):
    svg = ET.parse(path).getroot()
    width, height = float(svg.attrib["width"]), float(svg.attrib["height"])
    if width != height or width < 48 or path.stat().st_size > 5 * 1024 * 1024:
        raise ValueError("Icon dimensions/size invalid")
    if any(e.tag.split("}")[-1] in {"script", "foreignObject", "image"} for e in svg.iter()):
        raise ValueError("Unexpected active/external SVG content")
    return width, height


def validate_raster_icon(path):
    width, height = png_size(path)
    if width != height or width < 48 or width > 4096 or path.stat().st_size > 5 * 1024 * 1024:
        raise ValueError("Icon dimensions/size invalid")
    return width, height


def local_plugin_source(entry):
    source = entry.get("source")
    if isinstance(source, str):
        return source
    if isinstance(source, dict) and source.get("source") == "local":
        return source.get("path")
    raise ValueError("Marketplace plugin source must be a local ./ path")


def validate_marketplace(root, relative, plugin_name):
    data = load_json(root / relative)
    if not isinstance(data.get("name"), str) or not data["name"].strip():
        raise ValueError(f"{relative} is missing a marketplace name")
    plugins = data.get("plugins")
    if not isinstance(plugins, list) or len(plugins) != 1:
        raise ValueError(f"{relative} must list exactly one plugin")
    entry = plugins[0]
    if entry.get("name") != plugin_name:
        raise ValueError(f"{relative} plugin name must match plugin.json")
    source = local_plugin_source(entry)
    if source != "./":
        raise ValueError(f"{relative} must point to the local plugin at ./")
    resolved = (root / source).resolve()
    if not resolved.is_relative_to(root.resolve()) or not (resolved / "plugin.json").is_file():
        raise ValueError(f"{relative} source path is invalid")
    return data


def validate_package(root=ROOT):
    if (root / "bin").exists():
        raise ValueError("A top-level bin/ directory blocks claude.ai and Cowork installs")
    manifest = load_json(root / "plugin.json")
    allowed = {"$schema", "name", "version", "description", "author", "homepage", "repository", "license", "keywords", "extensions"}
    if set(manifest) - allowed or manifest["$schema"] != "https://agent-plugins.org/schemas/1.0.0/plugin.schema.json":
        raise ValueError("Portable manifest schema/fields invalid")
    if not re.fullmatch(r"[a-z0-9]+(?:-[a-z0-9]+)*", manifest["name"]):
        raise ValueError("Invalid package name")
    claude = load_json(root / ".claude-plugin/plugin.json")
    gemini = load_json(root / "gemini-extension.json")
    for other, label in ((claude, ".claude-plugin/plugin.json"), (gemini, "gemini-extension.json")):
        for key in ("name", "version", "description"):
            if other.get(key) != manifest[key]:
                raise ValueError(f"{label} {key} must match plugin.json")
    claude_market = validate_marketplace(root, ".claude-plugin/marketplace.json", manifest["name"])
    codex_market = validate_marketplace(root, ".agents/plugins/marketplace.json", manifest["name"])
    if claude_market.get("description") and claude_market["description"] != manifest["description"]:
        raise ValueError("Claude marketplace description must match plugin.json")
    if not isinstance(claude_market.get("owner"), dict) or not claude_market["owner"].get("name"):
        raise ValueError("Claude marketplace requires owner.name")
    if not isinstance(codex_market.get("interface"), dict) or not codex_market["interface"].get("displayName"):
        raise ValueError("Codex marketplace requires interface.displayName")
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
    svg_path = root / "assets/icon.svg"
    png_path = root / "assets/icon.png"
    if not svg_path.is_file() or not png_path.is_file():
        raise ValueError("Both assets/icon.svg and assets/icon.png are required")
    validate_svg_icon(svg_path)
    png_width, png_height = validate_raster_icon(png_path)
    if (png_width, png_height) != (512, 512):
        raise ValueError("assets/icon.png must be 512x512")
    for value in (ext["onboardingSkill"], interface["logo"], interface["composerIcon"]):
        path = root / value
        if not value.startswith("./") or not path.is_file() or not path.resolve().is_relative_to(root.resolve()):
            raise ValueError("Invalid manifest resource path")
    for key in ("logo", "composerIcon"):
        path = root / interface[key]
        if path.suffix.lower() == ".svg":
            validate_svg_icon(path)
        elif path.suffix.lower() == ".png":
            validate_raster_icon(path)
        else:
            raise ValueError("Icons must be PNG or SVG")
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
    return {
        "skills": len(skills),
        "starter_characters": [len(x) for x in prompts],
        "icon": "512x512 PNG and 256x256 SVG",
        "manifests": [
            "plugin.json",
            ".claude-plugin/plugin.json",
            ".claude-plugin/marketplace.json",
            ".agents/plugins/marketplace.json",
            "gemini-extension.json",
        ],
        "scope": "local checks; not official dashboard certification",
    }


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
             if p.relative_to(root).as_posix() in {".claude-plugin/plugin.json", "LICENSE", "README.md", "CONTRIBUTING.md", "THIRD_PARTY.md"}
             or p.relative_to(root).parts[0] in {"skills", "assets", "docs", "examples"}]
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
    output = args.output
    claude_output = args.claude_output
    if output is None and claude_output is None:
        output = DEFAULT_CHATGPT_ZIP
        claude_output = DEFAULT_CLAUDE_ZIP
        if output.exists():
            output.unlink()
        if claude_output.exists():
            claude_output.unlink()
    if output:
        build(output)
        print(output)
    if claude_output:
        build_claude(claude_output)
        print(claude_output)
