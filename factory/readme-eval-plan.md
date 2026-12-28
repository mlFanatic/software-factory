# Eval Plan — README accuracy
Capability vs regression: documentation accuracy, not model quality.
## Gold/held-out sets
Requested section list as checklist.
## Deterministic graders
Link-existence script; section grep; roster/decompose/demo/verifier commands; test suite run.
## Judge calibration (if any)
None; deterministic checks only.
## pass@k / pass^k, latency, cost
Single measured run, labelled as such.
## Shifted-host / ablation
Install into a fresh temp repo to simulate a recipient.
## Regression gate
Verifier PASS + no broken relative links.
