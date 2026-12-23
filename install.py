"""Check recursive discovery or export all nine skills to a separate flat directory."""
from argparse import ArgumentParser
from pathlib import Path
from shutil import copyfile

ROOT = Path(__file__).resolve().parent
NAMES = ("quality-gate", "domain-immersion", "problem-discovery", *("hackathon-" + n for n in ("intelligence", "judge", "execution", "pitch", "audit")))


def install(destination):
    destination = destination.resolve()
    if destination == ROOT.parent or ROOT in (destination, *destination.parents):
        raise SystemExit("Choose a separate skills directory outside the checkout and its parent.")
    pending = []
    for name in ("hackathon-ideas", *NAMES):
        source = ROOT if name == "hackathon-ideas" else ROOT / "skills" / name
        target = destination / name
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
    parser.add_argument("--dest", type=Path,
                        help="Export to a separate, non-recursive client's skills directory")
    dest = parser.parse_args().dest
    if dest is not None:
        install(dest.expanduser())
    else:
        for name in NAMES:
            sibling = ROOT.parent / name
            if sibling.exists():
                print(f"Possible duplicate, review before moving: {sibling}")
        print("Recursive discovery uses this checkout directly. No files copied.")
