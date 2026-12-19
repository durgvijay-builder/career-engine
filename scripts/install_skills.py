"""Copy the complete sibling skill bundle into an explicitly chosen local agent directory."""
import argparse
from pathlib import Path
import shutil

ROOT = Path(__file__).resolve().parents[1]


def install(target):
    target = target.resolve()
    source = ROOT / "skills"
    if target == source or target.is_relative_to(source):
        raise ValueError("Install destination must be outside source skills")
    skills = sorted(p for p in source.iterdir() if p.is_dir() and (p / "SKILL.md").exists())
    collisions = [p.name for p in skills if (target / p.name).exists()]
    if collisions:
        raise ValueError("No files changed; existing skills would collide: " + ", ".join(collisions))
    target.mkdir(parents=True, exist_ok=True)
    for p in skills:
        shutil.copytree(p, target / p.name, ignore=shutil.ignore_patterns("__pycache__", "*.pyc"))
    return [p.name for p in skills]


if __name__ == "__main__":
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--target", type=Path, required=True)
    args = p.parse_args()
    try:
        print("Installed skills: " + ", ".join(install(args.target)))
    except (ValueError, OSError) as exc:
        p.exit(2, str(exc) + "\n")
