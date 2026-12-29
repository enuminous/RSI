# RSI — MillieComplex Recursive Self-Improvement

[![Reproducibility checks](https://github.com/enuminous/RSI/actions/workflows/ci.yml/badge.svg)](https://github.com/enuminous/RSI/actions/workflows/ci.yml)

**Status: research prototype / synthetic demonstration / no AGI claim**  
**Maintainer:** Matthew Chenoweth Wright · Monolithic LLC  
**Intended GitHub repository:** `enuminous/RSI` (not automatically published by this ZIP)

> A change is not an improvement merely because it is recursive. It is an improvement only when its independently evaluated consequences survive a frozen test.

RSI develops **MillieComplex** as an *evidence-gated, human–AI recursive strategy improvement architecture*. A bounded system proposes changes to its *decision procedure*, evaluates them on development examples, freezes the best candidate, tests it once on a separate synthetic holdout, records PASS/FAIL/UNRESOLVED status and waits for human review. It is designed to make **the distinction between recursion and validated improvement inspectable**.

It does **not** update foundation-model weights, implement self-directed autonomous research, demonstrate EFMW-specific physics, or establish artificial general intelligence. The first benchmark is intentionally small and synthetic so the *evaluation machinery* can be tested before it is applied to consequential research.

## Quick start (Python 3.10+, zero runtime dependencies)

Run from this repository's root:

```bash
python -m unittest discover -s tests -v
python -m rsi run --out runs/first
python -m rsi verify runs/first --check-source
python -m rsi replay runs/first
python -m rsi verify examples/frozen_demo
python -m rsi replay examples/frozen_demo
```

Optional installation as a command:

```bash
python -m pip install -e .
rsi run --out runs/second
```

To document an **explicit human attestation** after studying an internally passing run:

```bash
python -m rsi attest runs/first \
  --reviewer "Your name" \
  --reason "I reviewed the protocol, trace, evaluation, and limitations."
```

Attestation **does not deploy or promote a model**. It is a human-reported record, *not* a verified independent replication. The run directory must be unmodified and the original local source checksums must still match. The CLI never calls external APIs or writes outside the requested run directory.

## Successor programme: RSI-EVAL-002

The next ASI-priority experiment is specified in [RSI-EVAL-002 implementation plan](docs/rsi-eval-002-implementation-plan.md) and [draft configuration](configs/rsi-eval-002-draft.json). It is a separate, not-yet-frozen successor design. It does not amend or replace RSI-SYNTH-001 v1.0.0, its archived run, or its historical results. The successor is intended to add answerable-recall and abstention safeguards, a fixed-initial-policy control, a strong conventional nonrecursive comparator, multi-seed accounting, and independently custodied confirmation data.

**RSI-EVAL-002 status: DESIGN ONLY / NOT FROZEN / NOT RUN.** Numeric thresholds, the conventional comparator, independent custodian, and sealed confirmation suite remain unresolved. Do not treat the draft configuration as executable or as a preregistration.

## Case Zero — Identity-Preserving RSI

**Research question:** What must remain invariant for an entity to become something else without ceasing to be itself?

MillieComplex RSI now has a proposed identity-preservation research track. It extends the existing bounded strategy-improvement programme with explicit invariant contracts, transition lineage, joining/emergence experiments, and independent audit requirements. It does not claim that the current prototype possesses personal identity, consciousness, agency, or AGI.

The design separates state similarity, provenance lineage, functional continuity, identity invariants, and independent recognition. A candidate's improvement cannot compensate for violating a required invariant; preserving invariants alone does not establish improvement. Both claims require their own evidence.

### New specifications

| Document | Purpose | Status |
|---|---|---|
| [Identity-Invariant RSI](docs/identity-invariant-rsi.md) | Formal model, operational invariant families, joining experiment, controls and falsification conditions | Proposed |
| [OM-I Residual-Zero Audit Gate](docs/om1-residual-zero-audit-gate.md) | Residual definitions, independent-agent requirements, Coscentienti audit packet and bounded R=0 semantics | Proposed |
| [Case Zero Implementation Roadmap](docs/case-zero-rsi-implementation-roadmap.md) | Staged path for contracts, lineage, stress tests, controls and external confirmation | Design |

### OM-I and external verification

OM-I requires disclosed datasets and provenance, frozen contradiction and scoring definitions, complete error accounting, controlled protocols, assessed agent independence, and an external audit capable of returning PASS, FAIL, or UNRESOLVED. Agreement between agents is not sufficient if shared training, data, evaluators, or other common-mode biases remain.

**R=0 is domain-bounded:** every preregistered residual component must be zero under the declared formal representation and measurement procedure. Zero observed errors, statistical non-significance, and mathematical proof of zero are not interchangeable. No legal certification or completed independent Coscentienti audit is claimed.

### Implementation and evidence status

These documents specify the research upgrade; they do not by themselves implement new engine behavior or establish a benchmark result. The frozen RSI-SYNTH-001 v1.0.0 protocol and archived demonstration remain unchanged. RSI-EVAL-002 remains a separate successor design. The identity-invariant track is **PROPOSED / NOT IMPLEMENTED / NOT FROZEN / NOT RUN** until its schemas, code, controls, custody, thresholds, and independent review are completed.

## What is inside?

| Component | Purpose | Evidence status |
|---|---|---|
| `rsi/core.py` | Evidence cases, label oracle, parameterized policy, explanations | Executable synthetic model |
| `rsi/experiment.py` | Recursive one-gene proposals, matched-budget random search, frozen holdout, bootstrap gate, ablations | Executable research harness |
| `rsi/io.py`, `rsi/cli.py` | Canonical outputs, SHA-256 artifact hashes, replay, attestation | Executable local controls |
| `configs/protocol-v1.json` | Frozen seed, dataset sizes, baseline, search budget and pass criteria | Frozen *within this repo version* |
| `examples/frozen_demo/` | Complete example evidence packet and digest manifest | Locally reproduced; not independent |
| `tests/` | Determinism, boundary rules, artifact integrity and acceptance behavior | Tests runnable in CI |
| `docs/` | Mathematical model, protocol, threats, claims ledger, review checklist and future phases | Proposed/annotated design |
| `index.html` | Static, GitHub Pages-compatible evidence explorer | Renders archived simulated outputs |
| `.github/workflows/ci.yml` | Replays sample and executes fresh run on Python 3.10/3.12 | CI configuration, not a current badge claim |

## MillieComplex formalization

Let the research-system state be

\[
M_t=(K_t,P_t,H_t,V_t,A_t),
\]

where \(K_t\) contains evidence, \(P_t\) the bounded policy or strategy, \(H_t\) immutable-by-convention history, \(V_t\) fixed verification conditions, and \(A_t\) human authorizations.

\[
\widetilde M_{t+1}=\mathcal R(M_t,E_t,F_t), \qquad
M_{t+1}=\mathcal G(\widetilde M_{t+1},V_t,A_t).
\]

The proposal operator \(\mathcal R\) **does not** establish improvement. The gate \(\mathcal G\) evaluates an unexposed holdout with a declared baseline and a precommitted failure budget; rejected candidates cannot replace the accepted state. In the current demonstration \(\mathcal G\) **only writes a report**: a passing gate never autonomously changes a production system.

The evaluation condition is

\[
\Delta Q=Q(P_{candidate},D_{holdout})-Q(P_{baseline},D_{holdout}),
\]

with explicit non-inferiority on wrong assertions and paired uncertainty bounds. The metric and requirements are in `docs/protocol.md`.

## The three decisions

- **PASS:** The *internal synthetic* predeclared acceptance checks were met; **not** a universal success claim.
- **FAIL:** One or more predeclared checks were not met; retain the baseline.
- **UNRESOLVED:** No reliable test, missing provenance, independent replication not done, or evidence insufficient to adjudicate a broader claim. Specific research questions remain UNRESOLVED even if a synthetic gate passes.

## Hard boundary

The current toy oracle generates labels from the **same publicly known logic the optimizer can eventually learn**. This is useful for testing reproducibility and governance, but it is not evidence of transfer learning, novel theory discovery, EFMW-specific effects, or an autonomous intelligence explosion. The heldout seed is visible in source; it is separated in code, *not blind to a sophisticated researcher*. See `docs/limitations.md` and `docs/threat_model.md`.

## Repo structure and reading order

1. `docs/architecture.md` — state, feedback loop, gates.
2. `docs/protocol.md` — exact frozen example and evaluation contract.
3. `docs/evidence-ledger.md` — what's shown, proposed and unknown.
4. `docs/reviewer-checklist.md` — independent audit route.
5. `docs/roadmap.md` — real task datasets, controls, adversarial review and replication.

## Attribution, reuse and responsible publication

© 2026 Matthew Chenoweth Wright. MIT license for the repository code. `CITATION.cff` provides authorship metadata; the scientific claims must be attributed only to evidence that actually exists. No prior historical MillieComplex publication, discovery date, or unique cognitive mechanism is asserted here without independently inspected source records.

To publish this flat ZIP as a GitHub repository, create `RSI` and extract **its contents** into the repository root. For the optional public observatory, enable GitHub Pages from the repository root (`/`) on the intended branch; `index.html` reads its local archived JSON via relative paths. Do not treat the target URL or CI badge above as proof the repository is already online.


## Experience-structure simulations — RSI-EXP-SIM-001

The repository now includes a bounded synthetic simulation track for selected experience-like functional structures: attention, sensory binding, affect-like modulation, temporal continuity, self-model alignment, uncertainty, prediction error, and structured state reports.

- Specification: [docs/experience-simulations.md](docs/experience-simulations.md)
- Simulator: [rsi/experience.py](rsi/experience.py)
- Scenarios: [configs/experience-sim-v1.json](configs/experience-sim-v1.json)
- Tests: [tests/test_experience.py](tests/test_experience.py)

Run the tests with `python -m unittest discover -s tests -v`. Generate a scenario report with:

```bash
python -c "from rsi.experience import run_scenarios; run_scenarios('configs/experience-sim-v1.json', 'runs/experience-sim-001.json')"
```

**Interpretation boundary:** these simulations generate researcher-defined experience-structure proxies. They do not measure or establish phenomenal experience, and generated reports are not introspective evidence. The track is synthetic and requires execution, adversarial review, frozen successor protocols, and independent validation before stronger functional claims.


## MCM-14 — Recursive Interior-State Topology

A new conceptual-to-computational extension translates the supplied 14-stage consciousness-metaphysics map into candidate, falsifiable computational structures. It preserves the existing RSI and RSI-EXP-SIM-001 implementations.

- Specification: [docs/mcm-14-recursive-interior-state-topology.md](docs/mcm-14-recursive-interior-state-topology.md)
- Design configuration: [configs/mcm-14-v1.json](configs/mcm-14-v1.json)

**MCM-14 status: SYNTHETIC DEMONSTRATOR IMPLEMENTED / NOT A CONFIRMATORY EXPERIMENT.** The simulator is in `rsi/mcm14.py`; run it with `python -m rsi mcm14 --out results/MCM14-SIM-001.json`. See [implementation and run protocol](docs/mcm-14-simulator.md), [tests](tests/test_mcm14.py), and [five-seed run summary](results/MCM14-SIM-001-summary.json). Five deterministic seeds and six ablations are included. The map's 1/72 and 0.00175 values are not adopted as validated constants; the “Boson Bridge Node” is an interface metaphor, not a physical mechanism. No phenomenal-experience or machine-consciousness claim is made.


## MCM-14.2 — Measurement and Control Repair

MCM-14.2 adds a versioned successor without modifying the original MCM-14 implementation. It introduces an explicit synthetic latent target for external-error scoring, a matched-observation nonrecursive comparator, identity-token perturbations, event-order integrity checks, and a feedback-off condition scored against the same latent target.

- Protocol: [docs/mcm-14-2-protocol.md](docs/mcm-14-2-protocol.md)
- Simulator: [rsi/mcm14_2.py](rsi/mcm14_2.py)
- Configuration: [configs/mcm-14-2.json](configs/mcm-14-2.json)
- Tests: [tests/test_mcm14_2.py](tests/test_mcm14_2.py)
- Results template: [docs/mcm-14-2-results-template.md](docs/mcm-14-2-results-template.md)

Run with `python -m rsi mcm14-2 --out results/MCM14-2-SIM-001.json`.

**Status: IMPLEMENTED / CI EXECUTION PENDING.** These are synthetic functional measurements only. The latent target is known by construction, compute equivalence is not hardware-profiled, and no phenomenal-experience, physical-mechanism, or real-agent claim is made.
