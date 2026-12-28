"""Validate architecture decomposition: dependency order, no cycles.

Usage: python3 factory/decompose.py factory/end-states/<slug>-plan.json
Plan shape: {"end_state_id": str, "tickets": [{id,title,depends_on,
allowed_paths,acceptance,risk,phase?}]}. Prints ordered ticket ids.
"""
from __future__ import annotations
import json, sys
from pathlib import Path

REQUIRED = ("id", "title", "depends_on", "allowed_paths", "acceptance", "risk")

def validate_plan(plan: dict) -> list[str]:
    """Return list of errors (empty = valid)."""
    errors: list[str] = []
    tickets = plan.get("tickets")
    if not plan.get("end_state_id"):
        errors.append("missing end_state_id")
    if not isinstance(tickets, list) or not tickets:
        return errors + ["tickets must be a non-empty list"]
    ids = [t.get("id") for t in tickets]
    if len(ids) != len(set(ids)):
        errors.append("duplicate ticket ids")
    known = set(ids)
    for t in tickets:
        for field in REQUIRED:
            if not t.get(field) and t.get(field) != []:
                errors.append(f"{t.get('id')}: missing {field}")
        for dep in t.get("depends_on", []):
            if dep not in known:
                errors.append(f"{t.get('id')}: unknown dependency {dep}")
            if dep == t.get("id"):
                errors.append(f"{t.get('id')}: self-dependency")
        if t.get("risk") not in ("low", "medium", "high"):
            errors.append(f"{t.get('id')}: risk must be low|medium|high")
    if not errors:
        try:
            topo_sort(tickets)
        except ValueError as e:
            errors.append(str(e))
    return errors

def topo_sort(tickets: list[dict]) -> list[str]:
    """Dependency-first order (Kahn, stable by phase then id). Raises on cycle."""
    by_id = {t["id"]: t for t in tickets}
    done: list[str] = []
    remaining = dict(by_id)
    while remaining:
        ready = [tid for tid, t in remaining.items()
                 if all(d in done for d in t.get("depends_on", []))]
        if not ready:
            raise ValueError(f"dependency cycle among {sorted(remaining)}")
        ready.sort(key=lambda tid: (by_id[tid].get("phase", 0), tid))
        for tid in ready:
            done.append(tid)
            del remaining[tid]
    return done

def main(argv: list[str] | None = None) -> int:
    argv = argv if argv is not None else sys.argv[1:]
    if len(argv) != 1:
        print("usage: decompose.py <plan.json>"); return 2
    plan = json.loads(Path(argv[0]).read_text())
    errors = validate_plan(plan)
    if errors:
        print("INVALID"); [print("-", e) for e in errors]; return 1
    print("VALID order:", " -> ".join(topo_sort(plan["tickets"])))
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
