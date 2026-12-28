"""Deterministic factory ticket generator: scan repo signals, propose candidates.

Signals: TODO/FIXME, stale-doc phrases, uncommitted drafts/notes, test gaps,
backlog headings. Never runs tests/builds, never edits source. Candidates serving the owner's approved end state are promoted autonomously
(see roles/intake.md); the owner approves only the end state.
"""
from __future__ import annotations
import argparse, hashlib, json, re, subprocess
from pathlib import Path

SKIP_DIRS = {".git", ".venv", "__pycache__", ".pytest_cache"}
TEXT_SUFFIXES = {".py", ".md", ".json", ".txt", ".yaml", ".yml", ".toml"}
STALE = re.compile(r"\b(prototype, local only|not applied|work in progress|uncommitted/untracked)\b", re.I)
TODO = re.compile(r"\b(TODO|FIXME|XXX|HACK)\b[: ]*(.*)")
# src module -> test file that covers it (beyond same-name convention)
TEST_ALIASES = {"agent": "test_tracing.py"}


def _files(root: Path) -> list[Path]:
    """Return scannable text files, excluding generated candidate output."""
    out = []
    for p in sorted(root.rglob("*")):
        if any(part in SKIP_DIRS for part in p.parts):
            continue
        if "factory/tickets/candidates" in p.as_posix():
            continue
        if p.is_file() and p.suffix in TEXT_SUFFIXES:
            out.append(p)
    return out


def _fingerprint(kind: str, path: str, detail: str) -> str:
    """Stable dedupe key for a signal."""
    return hashlib.sha1(f"{kind}|{path}|{detail.strip().lower()}".encode()).hexdigest()[:12]


def _candidate(kind: str, title: str, problem: str, path: str, detail: str,
               impact: int, effort: int, risk: str) -> dict:
    """Build one schema-conforming candidate ticket with ranking fields."""
    fp = _fingerprint(kind, path, detail)
    risk_penalty = {"low": 0, "medium": 1, "high": 3}[risk]
    return {
        "id": f"CAND-{fp[:8].upper()}",
        "title": title,
        "problem": problem,
        "acceptance": ["Signal resolved or explicitly accepted with reason recorded",
                       "pytest passes", "No behaviour change beyond ticket scope"],
        "allowed_paths": [path],
        "forbidden": ["push", "client data", "secrets"],
        "budget": {"max_files": 3, "max_minutes": 30 * effort},
        "stop_rule": "Stop only for irreversible/external/spending/client/secret actions, or end-state change.",
        "risk": risk,
        "status": "candidate",
        "approval_required": False,
        "source_signal": {"kind": kind, "path": path, "detail": detail[:240]},
        "scores": {"impact": impact, "effort": effort, "risk": risk,
                   "rank_score": round(impact * 2 - effort - risk_penalty, 2)},
        "fingerprint": fp,
    }


def preexisting_dirty(root: Path) -> list[str]:
    """Return currently dirty paths, to seed ticket baselines."""
    out = subprocess.run(["git", "status", "--porcelain"], cwd=root,
                         capture_output=True, text=True)
    return sorted({line[3:].strip() for line in out.stdout.splitlines() if line.strip()})


def scan_signals(root: Path) -> list[dict]:
    """Scan repo signals and return ranked, deduplicated candidates."""
    cands: dict[str, dict] = {}

    def add(c: dict) -> None:
        cands.setdefault(c["fingerprint"], c)

    for p in _files(root):
        rel = p.relative_to(root).as_posix()
        if rel.startswith("factory/tickets/"):
            continue
        for i, line in enumerate(p.read_text(errors="ignore").splitlines(), 1):
            m = TODO.search(line)
            if m and "generate_tickets" not in rel and "test_generate" not in rel:
                add(_candidate("todo", f"Resolve {m.group(1)} in {rel}:{i}",
                               f"{rel}:{i}: {line.strip()[:200]}", rel,
                               f"{i}:{line.strip()}", 3, 2, "low"))
            if STALE.search(line) and p.suffix == ".md":
                add(_candidate("stale_doc", f"Update stale doc {rel}:{i}",
                               f"Stale claim may mislead: {rel}:{i}: {line.strip()[:200]}",
                               rel, f"{i}:{line.strip()}", 2, 1, "low"))

    # Uncommitted drafts/notes: decide land, archive, or delete (human call).
    out = subprocess.run(["git", "status", "--porcelain"], cwd=root,
                         capture_output=True, text=True)
    for line in out.stdout.splitlines():
        path = line[3:].strip()
        if path.startswith(("drafts/", "notes/")):
            add(_candidate("uncommitted", f"Decide fate of uncommitted {path}",
                           f"{path} is uncommitted; land, archive, or delete it so repo state is truthful.",
                           path.rstrip("/"), path, 3, 1, "low"))

    # Test gaps: src module with no same-name (or aliased) test file.
    tests = {p.name for p in (root / "tests").glob("test_*.py")} if (root / "tests").exists() else set()
    for p in sorted((root / "src").glob("*.py")) if (root / "src").exists() else []:
        if p.name == "__init__.py":
            continue
        expected = TEST_ALIASES.get(p.stem, f"test_{p.stem}.py")
        if expected not in tests:
            rel = p.relative_to(root).as_posix()
            add(_candidate("test_gap", f"Add tests for {rel}",
                           f"{rel} has no {expected}; behaviour is unguarded.",
                           f"tests/{expected}", rel, 4, 2, "low"))

    # Backlog headings (## ...) in notes/backlog.md
    backlog = root / "notes" / "backlog.md"
    if backlog.exists():
        for line in backlog.read_text(errors="ignore").splitlines():
            if line.startswith("## "):
                title = line[3:].strip()
                add(_candidate("backlog", f"Backlog: {title}",
                               f"Queued in notes/backlog.md: {title}. Scope one sitting, measure, report.",
                               "notes/backlog.md", title, 4, 3, "medium"))

    dirty = preexisting_dirty(root)
    for c in cands.values():
        c["baseline"] = {"preexisting_dirty": dirty}
    ranked = sorted(cands.values(),
                    key=lambda c: (-c["scores"]["rank_score"], c["title"]))
    for i, c in enumerate(ranked, 1):
        c["rank"] = i
    return ranked


def existing_fingerprints(root: Path) -> set[str]:
    """Fingerprints already in approved tickets or prior candidates."""
    fps = set()
    for p in (root / "factory" / "tickets").rglob("*.json"):
        if p.name == "index.json":
            continue
        try:
            d = json.loads(p.read_text())
        except (ValueError, OSError):
            continue
        if isinstance(d, dict) and d.get("fingerprint"):
            fps.add(d["fingerprint"])
    return fps


def write_candidates(root: Path, cands: list[dict]) -> list[dict]:
    """Write new candidates + ranked index; skip already-known fingerprints."""
    outdir = root / "factory" / "tickets" / "candidates"
    outdir.mkdir(parents=True, exist_ok=True)
    known = existing_fingerprints(root)
    fresh = [c for c in cands if c["fingerprint"] not in known]
    for c in fresh:
        (outdir / f"{c['id']}.json").write_text(json.dumps(c, indent=2, sort_keys=True) + "\n")
    index = [{"rank": c["rank"], "id": c["id"], "title": c["title"],
              "scores": c["scores"], "source_signal": c["source_signal"],
              "approval_required": False} for c in cands]
    (outdir / "index.json").write_text(json.dumps(index, indent=2) + "\n")
    return fresh


def main() -> int:
    """CLI: scan, write candidates, print ranked summary."""
    ap = argparse.ArgumentParser()
    ap.add_argument("--root", default=str(Path(__file__).resolve().parent.parent))
    a = ap.parse_args()
    root = Path(a.root).resolve()
    cands = scan_signals(root)
    fresh = write_candidates(root, cands)
    print(json.dumps({"candidates_total": len(cands), "new": len(fresh),
                      "ranked": [{"rank": c["rank"], "id": c["id"], "title": c["title"],
                                  "rank_score": c["scores"]["rank_score"]} for c in cands]},
                     indent=2))
    print("AUTONOMY GATE: candidates within approved end state proceed; the owner approves end state only.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
