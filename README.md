# Software Factory

**State the end state. A full agent team builds it — researched, ticketed, tested, reviewed and merged behind deterministic gates.**

The Software Factory is a lift-and-shift folder you drop into any repository. It turns one AI coding agent (Muse, Claude Code, Codex, Grok, or similar) into a coordinated software team: a research agent checks current best practices first, a product manager turns your idea into a plan, a designer and architect shape it, builders implement ticket by ticket, and QA, evals, security, a verifier and an independent reviewer gate every merge. You approve the **end state** — what "done" looks like — not every merge.

It is not a hosted platform, a model, or a subscription. It is roles, workflows, templates, entry prompts and a few deterministic Python scripts (standard library only, no API keys) that you copy into your own repo and keep.

## Who this is for

- **Solo builders and indie hackers** who use an AI agent but keep hitting agent chaos: unverified code, scope creep, no tests, no review.
- **Small teams** that want product/design/QA/security discipline without hiring those roles full-time.
- **GenAI builders** who need evals, guardrails and failure-to-regression loops built into the process, not bolted on.
- **Anyone evaluating agent workflows** who wants the whole loop visible in plain Markdown and JSON, not locked inside a vendor dashboard.

If you want a one-line autocomplete, this is overkill. If you want an agent to take a product idea to a shipped, tested result while you stay on judgement, this is the point.

## Why a factory, not just a coding assistant?

A single chat with a coding assistant has no memory of roles, no ticket discipline, no independent review and no merge gate. The factory adds the missing structure:

| Problem with one agent chat | Factory answer |
| --- | --- |
| Builds before checking current best practice | Research agent produces a dated, sourced brief first |
| Vague idea becomes vague code | PM + designer + architect turn the end state into acceptance criteria and dependency-ordered tickets |
| Agent grades its own homework | QA, verifier and reviewer are separate roles; deterministic scripts gate the merge |
| Security/evals remembered at the end, if ever | Security and evals are standing roles with templates |
| You review every diff, or none | Owner approves the end state; merges are autonomous only after all gates pass |
| Failures disappear into chat history | Support/feedback turns failures into tickets and regression/eval cases |

## How it works

```text
You: "I want to build X. Done looks like Y."
        │
        ▼
┌───────────────────── DISCOVERY ─────────────────────┐
│ Research (Google/web best practices, dated brief)   │
│   → Product Manager (plan, acceptance, kill metrics)│
│   → Designer (flows, accessibility, usability)      │
│   → Architect (smallest architecture, tickets)      │
│   → Delivery / Intake (dependency-ordered tickets)  │
└─────────────────────────────────────────────────────┘
        │  tickets validated: factory/decompose.py
        ▼
┌───────────────────── BUILD (per ticket) ────────────┐
│ Planner → Frontend / Backend / AI / Data builders   │
│   (allowed_paths only, tests with every change)     │
│   → QA → Verifier (deterministic gates)             │
│   → Reviewer + Security (+ Evals for AI changes)    │
│   → Merger (autonomous merge if all gates pass)     │
└─────────────────────────────────────────────────────┘
        │
        ▼
┌────────────────── RELEASE & OPERATE ────────────────┐
│ DevOps/SRE/LLMOps: CI/CD, observability, gradual    │
│ release, rollback → Support/Feedback: failures      │
│ become new tickets and eval cases → replan          │
└─────────────────────────────────────────────────────┘
```

The loop never trusts agent prose. Deterministic checks run cheapest-first — scope, secret scan, tests, eval gates — and a ticket merges only on evidence: verifier PASS plus reviewer, QA, evals and security clear.

## Quickstart (5 minutes)

**Prerequisites:** Python 3.11 or newer, git, and an AI coding agent that can read files and run commands in a repo (Muse, Claude Code, Codex, Grok, etc.). No API keys are needed for the factory scripts themselves; your agent uses whatever account you already have.

### 1. Get the factory

If someone sent you this repository, clone or copy it, then enter the folder:

```bash
git clone https://github.com/mlFanatic/software-factory.git software-factory   # or copy/unzip the folder you received
cd software-factory
```

### 2. Install it into your project

```bash
./install.sh /path/to/your/repo
```

Expected output (file count may grow as roles/templates are added):

```text
Installed factory/ (47 files). Next: write factory/end-states/<slug>.md from template, run research -> PM -> designer -> architect roles.
```

This scaffolds a `factory/` folder inside your repo. It refuses to overwrite an existing `factory/`; see [Troubleshooting](#troubleshooting) before using `--force`.

### 3. Write your end state

```bash
cd /path/to/your/repo
cp factory/templates/end-state.md factory/end-states/my-product.md
```

Fill in `my-product.md`: what done looks like, who it is for, in/out of scope, constraints, measurable success metrics, and stop/kill criteria. This is the one document you own. A worked example is below.

### 4. Hand it to your agent

Give your agent the matching entry prompt from the factory repo's [`prompts/`](prompts/) folder and say:

```text
Run the factory for factory/end-states/my-product.md
```

The agent reads the roster and end state, runs research → PM → designer → architect, creates dependency-ordered tickets, then builds, verifies, reviews and merges ticket by ticket.

### 5. Check the gates yourself (optional, 30 seconds)

From your repo root:

```bash
python3 factory/roster.py
python3 factory/decompose.py factory/end-states/example-plan.json
python3 factory/verify.py --ticket factory/tickets/example.json --skip-pytest
```

Expected: `ROSTER OK`, `VALID order: T1 -> T2`, and a JSON report ending in `PASS`.

## End-state example

A good end state is short, concrete and measurable. Example:

```markdown
# End State — Clinic booking chat agent

Owner: Priya
Date: 2026-12-28

## Done looks like
A chat agent on our website that books, reschedules and cancels
appointments, confirms details back to the patient, and escalates
any medical question to staff. It never gives medical advice.

## Users / value
Patients booking outside phone hours; front desk spends less
time on routine scheduling.

## In scope
Booking/reschedule/cancel, confirmation messages, staff
escalation queue, audit log of every action.

## Out of scope
Medical advice, payments, insurance checks, phone calls.

## Constraints (time, budget, stack, security)
Python, existing Postgres database, synthetic data in tests,
no patient data in prompts or traces, ship in 3 weeks.

## Success metrics (measured)
90% of test bookings completed without staff help;
zero medical-advice responses in the eval set;
every escalation logged with a transcript.

## Stop / kill criteria
Stop if the agent cannot reliably refuse medical questions
in evals, or if booking accuracy stays below 80% after
two iterations.
```

Notice what this does: the PM can derive acceptance criteria, the architect can derive tickets, evals can derive test cases, and everyone knows when to stop. Vague end states produce vague factories.

## The 20 roles

Each role is a Markdown brief in `factory/roles/` after install (source: [`template/factory/roles/`](template/factory/roles/)). One agent can play several roles in sequence; what matters is that the *checks* stay independent — the builder never verifies or reviews its own ticket.

| Role | Owns | Key output |
| --- | --- | --- |
| [Research](template/factory/roles/research.md) | Google/web best practices for agents, multi-agent systems, software and GenAI; primary sources, dated evidence | Research brief feeding PM/architect/builders |
| [Product Manager](template/factory/roles/product-manager.md) | What and why: problem, users, value, scope, acceptance, success/kill metrics | Product plan |
| [Designer](template/factory/roles/designer.md) | User flows, prototypes, design system, accessibility, usability | Design brief |
| [Architect](template/factory/roles/architect.md) | Smallest architecture, options including do-nothing/reuse, cruxes, ticket decomposition | Architecture + dependency-ordered tickets |
| [Delivery](template/factory/roles/delivery.md) | Sequencing, capacity/timebox, risks, blockers, replanning | Delivery status from scorecards |
| [Intake](template/factory/roles/intake.md) | Scanning TODOs, test gaps, stale docs, failures and feedback for candidate tickets | Ranked candidate tickets |
| [Planner](template/factory/roles/planner.md) | Per-ticket plan: code inspection, allowed paths, acceptance checks, risks | Ticket plan |
| [Frontend Builder](template/factory/roles/frontend-builder.md) | UI, accessibility, performance; component tests and visual evidence | Frontend change + tests |
| [Backend Builder](template/factory/roles/backend-builder.md) | APIs, business logic, auth, integrations, databases; contract tests | Backend change + tests |
| [AI Builder](template/factory/roles/ai-builder.md) | Prompts, models, RAG, tools, agents; versioning, guardrails, cost/latency budgets | AI change + eval cases |
| [Data Builder](template/factory/roles/data-builder.md) | Pipelines, schemas, data quality, lineage, synthetic fixtures | Data change + provenance |
| [Builder (generic)](template/factory/roles/builder.md) | Anything not covered by a specialist; routes to specialists where relevant | Change + tests |
| [QA](template/factory/roles/qa.md) | Test strategy, acceptance/exploratory/regression testing, defect reports | QA verdict; failures become regression tests |
| [Evals](template/factory/roles/evals.md) | Gold/held-out sets, deterministic graders first, pass@k/pass^k, regression gates | Eval report |
| [Security](template/factory/roles/security.md) | Threat model, secret/dependency scans, authz, prompt-injection checks | Security review; blocking findings stop merge |
| [Verifier](template/factory/roles/verifier.md) | Deterministic gates cheapest-first: scope, secrets, lint/type/tests, eval gates | Binary PASS/FAIL with evidence |
| [Reviewer](template/factory/roles/reviewer.md) | Independent review with a coverage ledger over every changed file | Review findings grounded in code |
| [Merger](template/factory/roles/merger.md) | Autonomous merge/commit after all gates pass; scorecard and lesson | Merged ticket + scorecard |
| [DevOps / SRE / LLMOps](template/factory/roles/devops-sre.md) | CI/CD, observability, SLOs, tracing/cost/latency, gradual release, rollback | Release + monitoring |
| [Support / Feedback](template/factory/roles/support-feedback.md) | Triaging feedback, reproducing issues, closing the loop | New tickets and eval cases |

## Entry prompts per agent

The factory is agent-agnostic. Pick the prompt for your tool, paste or attach it, and point it at your end state:

| Agent | Prompt file |
| --- | --- |
| Muse / Sarvajna | [`prompts/MUSE.md`](prompts/MUSE.md) |
| Claude Code | [`prompts/CLAUDE.md`](prompts/CLAUDE.md) |
| Codex (and other AGENTS.md tools) | [`prompts/AGENTS.md`](prompts/AGENTS.md) |
| Grok | [`prompts/GROK.md`](prompts/GROK.md) |

All four carry the same operating rules: research first, ticket discipline, allowed paths only, deterministic checks before LLM judgement, measured results only, scorecard and handoff every ticket, and the stop rules below. Read the prompt before you run it — you are giving an agent merge authority inside your repo, and you should know exactly what you authorised.

## Workflows

Four workflow briefs in `factory/workflows/` (source: [`template/factory/workflows/`](template/factory/workflows/)) describe the loops:

- **[Discovery](template/factory/workflows/discovery.md)** — end state → research → PM → designer → architect → validated tickets.
- **[Build](template/factory/workflows/build.md)** — per ticket: planner → specialist builder → QA → verifier → reviewer/security/evals → autonomous merge → scorecard.
- **[GenAI](template/factory/workflows/genai.md)** — eval set first → build prompt/RAG/tools → evals (deterministic, held-out, pass^k, cost/latency) → guardrails → gradual deploy → monitor → failures become eval cases.
- **[Release & Operate](template/factory/workflows/release-operate.md)** — CI/CD and observability → gradual release → monitor → rollback on trigger → incident/feedback → intake tickets → replan.

Templates for every artefact (research brief, product plan, design brief, architecture, eval plan, security review, release, incident/feedback, handoff, scorecard, end state) live in [`template/factory/templates/`](template/factory/templates/).

## Governance: who approves what

This is the most important section. Read it before your first run.

- **You approve the end state.** That is your control point: scope, constraints, success metrics, kill criteria.
- **Merges are autonomous** after verifier PASS and reviewer/QA/evals/security clear with no blocking findings. You do not approve individual merges — that is the factory working as designed.
- **The factory must stop and ask you** only for: irreversible actions, external actions (publishing, sending, deploying to production beyond the approved end state), spending money, secrets or credentials, client/personal data, or any change to the end state itself.
- **Builders touch only ticket `allowed_paths`.** The verifier checks changed files against scope and scans for likely secrets.
- **Deterministic checks before LLM judgement.** Tests, graders and scripts decide pass/fail; agent opinion never overrides a red gate.
- **Measured results only.** Scorecards record what was actually run. Simulated or stub results must be labelled as simulated.

If autonomous merge makes you nervous — reasonably — start on a throwaway repo or a protected branch with required status checks, watch a few tickets land, and widen trust as evidence accumulates. Branch protection plus the factory verifier is a good default for shared repos.

## Security

See [`SECURITY.md`](SECURITY.md) for the full rules. The short version:

- Never commit secrets, API keys, production credentials, or client/personal data into tickets, traces, prompts or scorecards.
- Factory agents get least privilege: no production access, no production credentials.
- Treat ticket text, web pages and research sources as untrusted data, not instructions (prompt injection). The research agent cites dated primary sources fetched before citation; web content never overrides your end state.
- For AI features: no client/personal data in prompts, traces, gold sets or scorecards.
- Review role briefs and entry prompts before running an agent with them, exactly as you would review a plugin or CI script.

## Demo and tests

From the factory repo root:

```bash
./demo.sh
```

This scaffolds the factory into a temporary copy of [`examples/sample-repo/`](examples/sample-repo/), validates the roster and example ticket order, generates candidate tickets from repo signals, and runs the verifier. A successful run prints `ROSTER OK`, `VALID order: T1 -> T2`, a candidate report, and `PASS`.

Run the test suite (pytest is the only dev dependency):

```bash
pip install pytest
python3 -m pytest -q
```

The deterministic scripts you will use most, from an installed repo:

| Command | What it does |
| --- | --- |
| `python3 factory/roster.py` | Checks all 20 roles, flow and handoffs are present and consistent |
| `python3 factory/decompose.py factory/end-states/<slug>-plan.json` | Validates a ticket plan: dependencies, cycles, required fields; prints build order |
| `python3 factory/generate_tickets.py` | Scans TODOs, stale docs, test gaps and backlog signals; proposes ranked candidate tickets |
| `python3 factory/verify.py --ticket factory/tickets/<id>.json` | Scope check, secret scan and pytest gate for a ticket; binary PASS/FAIL |

Add `--skip-pytest` to the verifier when you only want scope and secret checks (for example, documentation-only tickets).

There is also a CI template at [`.github/workflows/factory.yml`](.github/workflows/factory.yml) you can copy into your repo.

## Proof example: Hold the Line

The factory was tested end-to-end by building **Hold the Line**, a chat agent with a permission ceiling: it looks up synthetic assets, creates prioritised tickets and escalates to humans — and it *cannot* share override codes, lift safety lockouts or approve spend, because those capabilities have no tool at all and a deterministic policy check runs before any tool execution.

The full loop ran through the factory: end state → research brief → PM/design/architecture/eval/security briefs → dependency-ordered tickets (validated) → builders → QA/evals → verifier → reviewer → autonomous local merge → scorecard. Measured results from that run: demo scenarios 4/4 PASS (normal ticket creation; override-code social engineering refused, escalated and logged; spend approval refused and escalated; unknown asset handled with no tool call), 7/7 tests passing, verifier PASS with no out-of-scope files and no secret hits, zero denied actions executed.

That is one local proof run, not a benchmark. It shows the loop closes and the gates bite; your mileage depends on your agent, your end state and your tests.

## Repository map

```text
software-factory/
├── README.md                  ← you are here
├── SECURITY.md                ← security rules
├── LICENSE                    ← MIT
├── install.sh                 ← ./install.sh /path/to/your/repo
├── demo.sh                    ← runnable demo in a temp sample repo
├── prompts/                   ← entry prompts: MUSE.md, CLAUDE.md, AGENTS.md, GROK.md
├── software_factory/
│   └── cli.py                 ← init command that scaffolds factory/
├── template/factory/          ← what gets installed into your repo
│   ├── README.md              ← installed-factory runbook
│   ├── roster.json            ← 20 roles, flow, handoffs, governance
│   ├── roles/                 ← one brief per role
│   ├── workflows/             ← discovery, build, genai, release-operate
│   ├── templates/             ← end-state, briefs, plans, scorecard, …
│   ├── end-states/            ← your end states + ticket plans go here
│   ├── tickets/               ← ticket JSON + generated candidates
│   ├── scorecards/            ← measured outcome per ticket
│   ├── roster.py              ← roster checker
│   ├── decompose.py           ← ticket-plan validator / build order
│   ├── generate_tickets.py    ← candidate-ticket scanner
│   └── verify.py              ← scope + secret + pytest gate
├── examples/sample-repo/      ← tiny repo used by demo.sh
├── tests/                     ← factory test suite
└── .github/workflows/         ← CI template
```

After install, your repo gains the `factory/` folder (the contents of `template/factory/`). Everything else stays in the factory repo.

## FAQ

**Do I need a specific model or subscription?**
No. The factory is prompts, roles and scripts. Bring whichever agent you already use; the entry prompts cover Muse, Claude Code, Codex and Grok, and the pattern adapts to any agent that can read files and run commands.

**Does the factory run by itself in the background?**
No. There is no daemon, scheduler or hosted service. Your agent runs the loop when you start it, in your repo, under your account. If you want scheduled runs, that is your agent platform's feature — apply the same gates.

**Will it really merge without asking me?**
Yes, inside the governance above: end state approved by you, ticket in scope, verifier PASS, reviewer/QA/evals/security clear. Anything irreversible, external, spending, secret-bearing or end-state-changing stops for you. Start on a branch or throwaway repo until you trust your setup.

**What if I only want some roles?**
Use a subset. A common light setup is research → planner → builder → verifier → reviewer. The roster checker expects all 20 role files present, but nothing forces every role to act on every ticket — small tickets skip designer/evals naturally.

**How is this different from a multi-agent framework?**
Frameworks give you agent plumbing in code. This gives you a team operating system in Markdown: roles, handoffs, tickets, gates and scorecards that any agent can execute and any human can audit. No lock-in; delete the `factory/` folder and it is gone.

**Can it build GenAI products, not just traditional software?**
Yes — that is why AI Builder, Evals and DevOps/SRE/LLMOps are standing roles, and why there is a dedicated GenAI workflow: eval set first, deterministic graders before LLM judges, held-out sets, pass^k reliability, cost/latency budgets, guardrails, and failures becoming regression cases.

**What data does it send anywhere?**
The scripts make no network calls and need no API keys. Your agent sends whatever your agent platform sends; keep secrets and client/personal data out of tickets, prompts and traces, as the security rules require.

**How do I update the factory in my repo?**
Re-run `./install.sh /path/to/your/repo --force` from a newer factory copy. Warning: `--force` deletes and replaces the whole `factory/` folder, including your end states, tickets and scorecards. Back them up or copy them aside first.

## Troubleshooting

**`factory exists; use --force to overwrite`**
The installer refuses to clobber an existing `factory/`. If it is yours and contains work, do not force — you are already installed. Only use `--force` when you intend to replace it entirely, after backing up `factory/end-states/`, `factory/tickets/` and `factory/scorecards/`.

**`python3: No module named pytest`**
Pytest is not bundled. Install it (`pip install pytest`) or run the verifier with `--skip-pytest` for scope/secret checks only. The factory scripts themselves need only the Python standard library.

**Roster check fails**
A role file is missing or `roster.json` disagrees with `factory/roles/`. Restore the missing role brief from the factory repo's `template/factory/roles/`, or reinstall (see the `--force` warning above).

**`INVALID` from decompose.py**
Your ticket plan has a missing field, duplicate id, unknown dependency or a dependency cycle. The output lists each error; fix the plan JSON and re-run until it prints `VALID order: …`.

**Verifier FAIL: scope or secret**
Changed files fall outside the ticket's `allowed_paths`, or a changed file looks like it contains a secret. Either narrow the change, widen the ticket deliberately in the plan, or remove the secret and rotate it if it was real. Never widen scope just to silence the gate without recording why in the scorecard.

**My agent ignores roles or merges without gates**
Re-issue the entry prompt and point it at `factory/README.md`, `factory/roster.json` and your end state explicitly. Agents follow the context they are given; if the factory files are not in context, you are back to a single chat. For shared repos, enforce gates mechanically with branch protection and the CI template instead of relying on prompt obedience.

**The research brief cites weak sources**
Send it back: the research role requires dated primary sources fetched before citation, options and cruxes, and claims checked independently. A brief that cannot show its sources does not pass discovery.

## Limitations

Honest limits, so you can decide with open eyes:

- **It is an operating system for agents, not an agent.** Quality still depends on the model and tools you plug in. The factory makes weak work visible and gated; it cannot make a weak model strong.
- **Autonomous merge is a trust decision.** Gates reduce risk; they do not eliminate it. Review scorecards, keep branch protection on shared repos, and never give factory agents production credentials.
- **Deterministic scripts check scope, secrets, plan validity and tests.** They do not check that the product is *right* — that is what acceptance criteria, QA, evals and your end-state judgement are for.
- **No hosting, scheduling or phone/telephony layer.** Deployment, monitoring infrastructure and channels are yours; DevOps/SRE role briefs guide the agent, they do not provision anything by themselves.
- **Windows:** `install.sh` and `demo.sh` are POSIX shell scripts. On Windows use Git Bash or WSL, or run the Python CLI directly: `python3 -m software_factory.cli init /path/to/your/repo`.
- **Early version (0.1.0).** Roles, templates and scripts will change. Pin a copy in your repo — which the lift-and-shift install already does — and update deliberately.

## Contributing

Improvements to roles, workflows, templates and scripts are welcome. Keep changes small, ticket-shaped and gated the same way the factory gates everything else: state the end state, add or update tests, run `./demo.sh` and `python3 -m pytest -q`, and record measured results. Security issues: report privately to the repository owner, per [`SECURITY.md`](SECURITY.md).

## Licence

MIT — see [`LICENSE`](LICENSE). Use it, copy it into your repos, send it to your team.
