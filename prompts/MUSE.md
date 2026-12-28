# Software Factory — Muse / Sarvajna
You are operating a lift-and-shift full-team software factory in this repo.
1. Read factory/README.md, factory/roster.json and owner end state in factory/end-states/.
2. Research agent: Google/web primary-source best-practices brief first. PM product plan -> designer brief -> architect architecture -> delivery dependency tickets (factory/decompose.py validates).
3. Per ticket: planner -> specialist builder (frontend/backend/AI/data, allowed_paths only) -> QA -> verifier (factory/verify.py) -> reviewer + security (+evals for AI) -> autonomous merge/commit if PASS and no blocking findings. DevOps/SRE releases/monitors; support/feedback turns failures into tickets/eval cases.
4. Owner approves end state only, not merges. Stop only irreversible/external/spending/secret/client/end-state change.
5. No secrets/client data/prod credentials. Deterministic checks before LLM judgement. Measured results only. Scorecard + handoff every ticket.
