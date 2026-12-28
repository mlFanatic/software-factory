"""Init command: scaffold factory/ into any repo. Stdlib only."""
from __future__ import annotations
import argparse, shutil
from pathlib import Path

def scaffold(target: Path, template: Path | None = None, force: bool = False) -> list[str]:
    """Copy template/factory into target/factory; return created paths."""
    template = template or Path(__file__).resolve().parent.parent / "template" / "factory"
    dest = target / "factory"
    if dest.exists() and not force:
        raise FileExistsError(f"{dest} exists; use --force to overwrite")
    if dest.exists():
        shutil.rmtree(dest)
    shutil.copytree(template, dest)
    return sorted(str(p.relative_to(target)) for p in dest.rglob("*") if p.is_file())

def main(argv: list[str] | None = None) -> int:
    """CLI entry: software-factory init [path] [--force]."""
    ap = argparse.ArgumentParser(prog="software-factory")
    sub = ap.add_subparsers(dest="cmd", required=True)
    i = sub.add_parser("init", help="scaffold factory/ into a repo")
    i.add_argument("path", nargs="?", default=".")
    i.add_argument("--force", action="store_true")
    a = ap.parse_args(argv)
    created = scaffold(Path(a.path).resolve(), force=a.force)
    print(f"Installed factory/ ({len(created)} files). Next: write factory/end-states/<slug>.md from template, run research -> PM -> designer -> architect roles.")
    return 0
if __name__ == "__main__":
    raise SystemExit(main())
