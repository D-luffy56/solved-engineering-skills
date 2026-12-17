"""Install the packaged solveD skills into a project without running them."""
import argparse
from pathlib import Path
import shutil
import sys

TARGETS = {"codex": (".agents", "skills"), "claude": (".claude", "skills")}
ROOT = Path(__file__).resolve().parent

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--agent", required=True, choices=(*TARGETS, "both", "custom"))
    parser.add_argument("--project", default=".", help="Existing target project (default: current directory)")
    parser.add_argument("--skills-dir", help="Project-relative skill directory for --agent custom")
    parser.add_argument("--dry-run", action="store_true", help="Preview without writing files")
    opts = parser.parse_args()
    project = Path(opts.project).resolve(strict=True)
    if not project.is_dir():
        parser.error("--project must be an existing directory")
    if (opts.agent == "custom") != bool(opts.skills_dir):
        parser.error("--skills-dir is required only for --agent custom")
    if opts.agent == "custom":
        rel = Path(opts.skills_dir)
        if rel.is_absolute() or rel.drive or ".." in rel.parts or not rel.parts or ".git" in rel.parts:
            parser.error("--skills-dir must be a directory inside the project, outside .git")
        rels = [rel]
    else:
        rels = [Path(*v) for k, v in TARGETS.items() if opts.agent in (k, "both")]

    skills = sorted(p for p in (ROOT / "skills").iterdir() if p.is_dir() and (p / "SKILL.md").is_file())
    if len(skills) != 98 or any(p.name.casefold() == "rocketsmith" for p in skills):
        raise RuntimeError("Expected the 98 reviewed skill folders from this checkout.")
    if any(p.is_symlink() or any(q.is_symlink() for q in p.rglob("*")) for p in skills):
        raise RuntimeError("Refusing to copy a linked file or folder.")
    notices = [ROOT / name for name in ("LICENSE-BaratiLab", "LICENSE-CAE-Agent-Hub", "CAE_AGENT_HUB_SOURCE.md", "MECHANICAL_SKILLS_SOURCE.md")]
    if not all(p.is_file() for p in notices):
        raise RuntimeError("Required upstream notices are missing.")

    destinations = [project / rel for rel in rels]
    notice_dir = project / ".solved-engineering-skills-notices"
    for dest in [*destinations, notice_dir]:
        dest.resolve().relative_to(project)
        if dest.is_symlink() or (dest.exists() and not dest.is_dir()):
            raise RuntimeError(f"Not a regular destination directory: {dest}")
    copies = [(src, dest / src.name) for dest in destinations for src in skills]
    for _, path in copies:
        if path.exists() or path.is_symlink():
            raise RuntimeError(f"Existing skill will not be overwritten: {path}")
    for src in notices:
        dst = notice_dir / src.name
        if dst.is_symlink() or (dst.exists() and (not dst.is_file() or dst.read_bytes() != src.read_bytes())):
            raise RuntimeError(f"Existing notice will not be overwritten: {dst}")
    for dest in destinations:
        print(f"{'Would install' if opts.dry_run else 'Installing'} {len(skills)} skills: {dest}")
    if opts.dry_run:
        return
    for src, dst in copies:
        dst.parent.mkdir(parents=True, exist_ok=True)
        shutil.copytree(src, dst)
    notice_dir.mkdir(exist_ok=True)
    for src in notices:
        if not (notice_dir / src.name).exists():
            shutil.copy2(src, notice_dir / src.name)
    print("Done. Reopen the agent in the target project if it has not picked up the skills.")

if __name__ == "__main__":
    try:
        main()
    except (OSError, RuntimeError, ValueError) as exc:
        print(f"Install stopped: {exc}", file=sys.stderr)
        sys.exit(1)
