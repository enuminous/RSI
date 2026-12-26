# Case Zero RSI Upgrade — Implementation Roadmap

**Repository:** enuminous/RSI  
**Status:** DESIGN ADDITION / IMPLEMENTATION PENDING

## Objective

Integrate identity-preserving recursive improvement and OM-I external audit into the existing MillieComplex RSI codebase without replacing its implementation or modifying the frozen RSI-SYNTH-001 archive.

## Stage 0 — Preserve baseline

- Keep RSI-SYNTH-001 v1.0.0, its configuration, example run, and historical outputs unchanged.
- Keep current CLI, deterministic replay, hashes, human attestation, and no-network/no-auto-promotion boundary.
- Record the parent commit and hashes for all successor artifacts.

## Stage 1 — Typed invariant contract

Implement a versioned invariant schema with:
- stable invariant ID and description;
- predicate implementation/version;
- required evidence references;
- measurement semantics and tolerance;
- severity and failure policy;
- owner and independent reviewer;
- immutable protocol hash.

Unknown or unmeasurable predicates must produce UNRESOLVED, never implicit PASS.

## Stage 2 — Transition and lineage ledger

Record parent artifact hashes, candidate hash, declared mutation, invariant results, evaluator version, run ID, and human authorization. Reject missing parents, altered historical records, unauthorized mutation, or evaluator/protocol changes.

## Stage 3 — Identity stress suite

Add fixtures for provenance break, constraint deletion, interface drift, parent-child confusion, duplicate candidates, forged lineage, and valid bounded transformation. Test expected PASS/FAIL/UNRESOLVED outcomes.

## Stage 4 — Recursive improvement controls

Implement the fixed-initial-policy control and conventional nonrecursive comparator described in RSI-EVAL-002. Add multiple seeds and complete resource accounting. Enforce a usefulness/answerable-recall floor so abstention cannot game accuracy.

## Stage 5 — OM-I audit packet

Generate a machine-readable residual vector, per-case outputs, source and dataset manifests, agent-independence declarations, replay instructions, and auditor disposition. The candidate may propose but cannot sign its own external audit.

## Stage 6 — Independent confirmation

Do not freeze a confirmatory protocol until the independent custodian, evidence families, sealed test manifest, scorer, thresholds, sample size/power analysis, comparator, and external reviewer are named and documented. Timestamp protocol and code hashes before blind evaluation.

## Release gates

1. Unit tests and deterministic replay pass.
2. Invariant stress tests demonstrate expected classifications.
3. Baseline and successor artifacts remain separate.
4. Resource and comparator fairness are documented.
5. External custodian and independent auditor complete their roles.
6. No R=0 or legal-measurement claim is made before external evidence supports the bounded statement.

## Current disposition

The roadmap and research specifications are committed as design documents only. No new RSI engine behavior, benchmark outcome, independent replication, or certification is implied by their publication.
