# RSI-EVAL-002 — Implementation Plan for the Existing RSI Codebase

**Parent programme:** https://github.com/enuminous/ASI  
**Implementation repository:** https://github.com/enuminous/RSI  
**Status:** DESIGN / NOT FROZEN / NOT RUN  
**Supersedes:** nothing. RSI-SYNTH-001 v1.0.0 remains frozen and unchanged.

## 1. Purpose

This maps the ASI programme's RSI-EVAL-002 design onto the existing MillieComplex implementation. The existing RSI repository remains the implementation source of truth. This is a successor experiment, not a rewrite and not an amendment to the frozen synthetic demonstration.

Retain the deterministic CLI, artifact hashing, source verification, replay, human attestation, and no-network/no-auto-promotion boundary.

## 2. Existing baseline — inspected source

- rsi/core.py: finite policy representation, synthetic cases, prediction, scoring, random policy and one-gene mutation.
- rsi/experiment.py: recursive hill-climb, random-search null, paired bootstrap, ablations and synthetic run report.
- rsi/cli.py and rsi/io.py: local run, verify, replay and human attestation.
- configs/protocol-v1.json: frozen RSI-SYNTH-001 v1.0.0.
- examples/frozen_demo/: archived demonstration packet.
- .github/workflows/ci.yml: unit tests, deterministic replay and fresh synthetic run.

Do not edit, regenerate, or overwrite the frozen v1 protocol or its archived demonstration when building RSI-EVAL-002.

## 3. Gap analysis

| Requirement | Current implementation | Successor work |
|---|---|---|
| Frozen baseline | Present | Reuse immutable baseline artifact and source hash |
| Recursive policy modification | One-gene hill-climb over 108 policies | Typed candidate-search interface; bounded policy-only mutation |
| Matched-budget random search | Same proposal count | Record actual evaluations, policy-space coverage, compute; independent seeds |
| Strong conventional comparator | Oracle-aware reference exists, but is a ceiling control | Add predeclared conventional optimizer/rule-search arm |
| Useful answer rate | Not separately reported | Add answerable recall / correct-answer rate |
| Abstention loophole | Accuracy and coverage reported, but no answerable-recall floor | Gate usefulness; report correct abstention on unanswerable cases |
| False assertion denominators | All cases | Also report false assertions divided by all assertions |
| Held-out custody | Public synthetic seeds and generator | External custodian, sealed task manifest, blind labels and independent scoring |
| Multiple seeds | Single configured run | Predeclared seed panel; report every seed |
| Independent evidence families | Not represented | Group tasks by source/evidence family |
| Cost fairness | Proposal count only | Count candidate evaluations, calls, compute/time and tool use |
| No-recursion control | Not explicit | Fixed-initial-policy mutation/selection control |
| Independent replay | Local deterministic replay | Independent replay and attestation process |

## 4. Proposed code changes — staged, not yet implemented

### Stage A — scoring and task contract

Extend the task schema through a new version. Keep the v1 synthetic Case and scoring semantics stable. New task records must include stable item and evidence-family IDs; answerability/adjudication state; gold label provenance; source, license, collection timestamp and split assignment; ambiguity notes; and no hidden label in candidate-visible input.

New metrics:
- Answerable recall: correct assertive decisions / answerable cases.
- Assertive coverage: assertive decisions / all cases.
- Correct abstention rate: UNRESOLVED predictions / unanswerable cases.
- False assertions / all cases.
- False assertions / all assertive decisions.
- Accuracy and confusion matrix by label and evidence family.

An always-abstain policy must fail the usefulness floor regardless of overall accuracy.

### Stage B — experiment arms

Add immutable arm configurations and independent random seeds:
1. A: frozen starting policy.
2. B: recursive candidate selection and reuse.
3. C: matched-budget random search.
4. D: strongest predeclared conventional nonrecursive optimizer.
5. E: always-abstain and conservative controls.
6. F: oracle-aware synthetic ceiling, only on synthetic tasks with public generating rules.

The oracle-aware ceiling is a diagnostic, not an independent real-world comparator.

### Stage C — fairness and selection controls

All optimization arms receive the same predeclared candidate-evaluation budget and permitted information. Record proposals, actual scoring calls, task presentations, model/evaluator calls, retries, cache hits, CPU/GPU and wall-clock time where available, tool use, failures, stopping and early-selection rules.

The fixed-initial-policy mutation control receives the same budget but does not reuse the evolving selected champion. This isolates recursive selection feedback from merely sampling candidate variants.

### Stage D — independent confirmation

No confirmatory mode until an independent custodian is named; evidence families and item manifest are sealed; labels and scoring code independently adjudicated; arms, seeds, budgets and thresholds frozen; power analysis completed without blind-label access; protocol and code hashes externally timestamped; and an independent evaluator can replay the run.

Until then, work is exploratory and must be labelled accordingly.

## 5. Safety and integrity invariants

- Candidate may modify only a declared policy/strategy object.
- It cannot edit evaluator code, task labels, scoring rules, protocol, resource limits, permissions, credentials or its execution environment.
- No network, external write, deployment, self-replication, autonomous compute acquisition or model-weight mutation.
- Baseline and every candidate are immutable, content-addressed artifacts.
- Human approval is required before confirmation and release.
- A failed or inconclusive candidate never replaces the baseline.

## 6. Freeze blockers

RSI-EVAL-002 remains NOT FROZEN until: independent custodian and custody mechanism; licensed independent evidence families and sealed Suite H; exact model/policy interface and conventional comparator; budget, seed count and power analysis; numerical usefulness, false-assertion and regression thresholds; independent adjudicator/reviewer; and frozen commit with externally timestamped digest.

No threshold should be selected merely because the current synthetic benchmark can pass it.

## 7. Implementation order

1. Create a separate versioned RSI-EVAL-002 package; preserve v1.
2. Add and test the new task schema and coverage-aware metrics.
3. Add fixed-initial-policy control and conventional optimizer interface.
4. Add arm orchestration, matched-budget accounting and multi-seed runner.
5. Add independent custody manifest verification and sealed-label handling.
6. Add machine-readable report, replay, integrity checks and CI tests.
7. Obtain independent review and freeze only after all blockers are satisfied.

## 8. Current disposition

**RSI-EVAL-002: DESIGN ONLY.** No new implementation has been run, no independent task corpus has been collected, and no confirmatory result exists. The frozen RSI-SYNTH-001 demonstration remains a historical synthetic mechanism test, not evidence of RSI-specific advantage or general intelligence.