"""Install new skills beside this checkout without overwriting local changes."""
from argparse import ArgumentParser
from pathlib import Path
from shutil import copyfile

ROOT = Path(__file__).resolve().parent
NAMES = ("intelligence", "judge", "execution", "pitch", "audit")


def install(destination):
    pending = []
    for name in NAMES:
        source = ROOT / "skills" / ("hackathon-" + name)
        target = destination / source.name
        if target.is_symlink() or getattr(target, "is_junction", lambda: False)():
            raise SystemExit(f"Refusing linked destination {target}")
        files = [Path("SKILL.md"), Path("agents/openai.yaml")]
        if not all((source / p).is_file() for p in files):
            raise SystemExit(f"Incomplete source {source}")
        if target.exists():
            if all((target / p).is_file() and (target / p).read_text(encoding="utf-8")
                   == (source / p).read_text(encoding="utf-8") for p in files):
                print(f"Already installed: {target}")
                continue
            raise SystemExit(f"Review existing directory before installing: {target}")
        pending.append((source, target, files))
    for source, target, files in pending:
        target.mkdir(parents=True, exist_ok=False)
        for relative in files:
            (target / relative).parent.mkdir(exist_ok=True)
            copyfile(source / relative, target / relative)
        print(f"Installed: {target}")


if __name__ == "__main__":
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("--dest", type=Path, default=ROOT.parent,
                        help="Skills directory (defaults to the parent of this checkout)")
    install(parser.parse_args().dest.expanduser())
