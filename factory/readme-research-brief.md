# Research Brief — README best practices
Question: How should a beginner README for a lift-and-shift agent factory be structured?
Date: 2026-12-28
## Sources fetched (primary first, dated)
- Search 2026-12-28 summarising GitHub Docs: README covers what project does, why useful, how to get started, where to get help, who maintains it; clear headings give navigation. https://blog.rajibsai.com/readme-template-for-every-repo/
- https://gitdebt.com/blog/readme-best-practices — first screen: what, install, licence; copy-paste install; smallest working example; rerun install in clean directory.
- https://byteledger.vizleo.com/blog/how-to-write-a-readme-2026 — title+one-liner, quickstart, usage, configuration, licence; quickstart must work fresh, test it.
No Wikipedia used.
## Options / best practices
What/why/who first, quickstart before depth, runnable commands with expected output, usage by task, troubleshooting, limitations, licence.
## Cruxes
Accuracy over marketing: every command/link must exist and be run; autonomous-merge governance must be explicit, not hidden.
## Claims checked independently
Repo inspected: 20 role files, 4 prompts, 4 workflows, install/demo scripts, tests. Commands run locally before writing expected outputs.
## Recommendation
Detailed single README (owner asked sendable), tables for roles/prompts, text flow diagram, FAQ.
## Risks / unknowns
No public remote yet, so clone URL is a placeholder; pytest is not bundled.
