"""Check full-team roster, roles, templates, workflows present. Stdlib only."""
from __future__ import annotations
import json, sys
from pathlib import Path
def check(root: Path) -> list[str]:
    """Return missing factory pieces under root (factory dir)."""
    data=json.loads((root/"roster.json").read_text()); missing=[]
    for r in data["roles"]:
        if not (root/"roles"/f"{r}.md").exists(): missing.append(f"roles/{r}.md")
    for t in ["end-state","research-brief","product-plan","design-brief","architecture","handoff","eval-plan","security-review","release","incident-feedback","scorecard"]:
        if not (root/"templates"/f"{t}.md").exists(): missing.append(f"templates/{t}.md")
    for w in ["discovery","build","genai","release-operate"]:
        if not (root/"workflows"/f"{w}.md").exists(): missing.append(f"workflows/{w}.md")
    return missing
def main() -> int:
    root=Path(__file__).resolve().parent; missing=check(root)
    print("ROSTER OK" if not missing else "MISSING: "+", ".join(missing)); return 0 if not missing else 1
if __name__=="__main__": raise SystemExit(main())
