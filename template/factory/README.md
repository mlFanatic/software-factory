# Factory (installed) — full team
Flow: client end state -> research best-practices -> PM -> designer -> architect -> delivery/intake tickets -> planner -> frontend/backend/AI/data builders -> QA -> verifier -> reviewer/security/evals -> autonomous merge -> DevOps/SRE release/monitor -> support/feedback -> replan.
Owner sets/approves end state only. Merge autonomous after verifier PASS + reviewer/QA/evals/security clear. Stop only irreversible/external/spending/secret/client/end-state change.
Roles: see roster.json + roles/. Templates: templates/. Workflows: workflows/.
Commands: python3 factory/roster.py ; python3 factory/generate_tickets.py ; python3 factory/decompose.py factory/end-states/<slug>-plan.json ; python3 factory/verify.py --ticket factory/tickets/<id>.json
