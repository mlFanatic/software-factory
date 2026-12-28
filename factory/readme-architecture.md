# Architecture — README structure
End state: detailed-readme
## Options considered (incl do nothing/reuse)
Do nothing (too thin to send); docs folder (owner asked README only); detailed single README (chosen).
## Cruxes
Sendability vs length: front-load quickstart, reference material after.
## Chosen smallest architecture
One README, sections in reader-question order, relative links to roles/prompts/workflows.
## Components & interfaces
Install script -> factory/ scaffold; prompts -> agent; deterministic scripts -> gates.
## Data & security
No secrets/client data; --force overwrite warning; autonomous merge risks stated.
## Ticket decomposition (dependency order)
R1 research -> R2 briefs -> R3 write -> R4 QA/verify/review/merge (VALID).
## Risks & replan triggers
If a command fails verification, fix README wording, not code (out of scope).
