"""Deterministic factory verifier: scope, secret scan, pytest."""
from __future__ import annotations
import argparse, json, re, subprocess, sys
from pathlib import Path

SECRET = re.compile(r"(api[_-]?key|secret|password|token)\s*[:=]\s*['\"][^'\"]{8,}['\"]|-----BEGIN .*PRIVATE KEY-----", re.I)

def changed_files(root: Path) -> list[str]:
    """Return git changed+untracked paths."""
    out = subprocess.run(["git", "status", "--porcelain"], cwd=root, capture_output=True, text=True)
    return [line[3:].strip() for line in out.stdout.splitlines() if line.strip()]

def scope_check(changed: list[str], allowed: list[str]) -> list[str]:
    """Return changed paths outside allowed prefixes."""
    return [p for p in changed if not any(p == a or p.startswith(a.rstrip("/") + "/") for a in allowed)]

def secret_scan(root: Path, paths: list[str]) -> list[str]:
    """Return paths containing likely secrets."""
    hits = []
    for p in paths:
        f = root / p
        if f.is_file() and f.suffix in {".py", ".md", ".json", ".txt", ".yaml", ".yml"}:
            if SECRET.search(f.read_text(errors="ignore")):
                hits.append(p)
    return hits

def main() -> int:
    """Run gates cheapest-first; binary exit."""
    ap = argparse.ArgumentParser(); ap.add_argument("--ticket", required=True); ap.add_argument("--skip-pytest", action="store_true")
    a = ap.parse_args(); root = Path(__file__).resolve().parent.parent
    ticket = json.loads((root / a.ticket).read_text()) if not Path(a.ticket).is_absolute() else json.loads(Path(a.ticket).read_text())
    changed = changed_files(root)
    # Factory scaffolding itself is always in scope for v1 pilot
    allowed = ticket["allowed_paths"] + ["factory/"]
    bad = scope_check(changed, allowed)
    # Pre-existing untracked work is reported, not failed, if listed in ticket baseline
    pre = set(ticket.get("baseline", {}).get("preexisting_dirty", []))
    bad = [p for p in bad if p not in pre and not any(p.startswith(x) for x in pre)]
    secrets = secret_scan(root, [p for p in changed if p != "factory/verify.py"])
    print(json.dumps({"changed": changed, "out_of_scope": bad, "secret_hits": secrets}, indent=2))
    if bad or secrets:
        print("FAIL scope/secret"); return 1
    if not a.skip_pytest:
        py = root / ".venv/bin/python"
        r = subprocess.run([str(py) if py.exists() else sys.executable, "-m", "pytest", "-q"], cwd=root)
        if r.returncode: print("FAIL pytest"); return 1
    print("PASS"); return 0

if __name__ == "__main__":
    raise SystemExit(main())
