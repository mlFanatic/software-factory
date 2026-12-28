# Security Review — README
Threat model: reader copies commands; agent runs with repo access; autonomous merge.
## Authn/authz
No credentials requested. Least privilege, branch protection recommended in README.
## Secrets/data/privacy
Explicit: no secrets/client/personal data in tickets, traces, prompts, scorecards.
## Prompt injection / tool abuse
Web/ticket text is untrusted data; research briefs dated, sources fetched.
## Dependencies/supply chain
Stdlib-only scripts; pytest separate; review prompts/roles before running an agent.
## Blocking findings
None. --force deletes existing factory/ — must be warned in README.
