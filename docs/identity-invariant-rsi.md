# Case Zero — Identity-Invariant Recursive Self-Improvement

**Programme:** MillieComplex RSI  
**Status:** PROPOSED / NOT IMPLEMENTED / NOT FROZEN / NOT RUN  
**Parent:** RSI-SYNTH-001 v1.0.0 (preserved unchanged)  
**Research question:** What must remain invariant for an entity to become something else without ceasing to be itself?

## 1. Purpose

This specification extends the research agenda of MillieComplex RSI. It does not claim that the current prototype possesses persistent personal identity, consciousness, agency, or general intelligence. It defines a testable engineering question: can a bounded decision system undergo controlled changes while preserving explicitly declared identity-bearing properties and maintaining a verifiable lineage?

RSI means recursive self-improvement in this repository. The candidate system may propose revisions to a bounded policy. It may not rewrite its evaluator, protocol, evidence, permissions, or own audit record.

## 2. Core distinction

A transformation can change an entity's internal structure without necessarily destroying its identity. Conversely, copying a state, retaining a name, or producing a similar output does not by itself establish continuity.

We therefore distinguish:

- **State similarity:** two versions have similar parameters or behavior.
- **Lineage:** a cryptographically and procedurally recorded derivation relationship.
- **Functional continuity:** preservation of declared capabilities and constraints.
- **Identity invariant:** a preregistered predicate over the transition that must remain true.
- **Recognition:** an independent procedure that decides whether the post-transformation system satisfies the continuity contract.

These are separate observables. None may be silently substituted for another.

## 3. Formal model

Let the system at step t be:

\[
M_t=(K_t,P_t,H_t,V_t,A_t,I_t)
\]

where:

- K: evidence and its provenance;
- P: bounded decision policy;
- H: append-only-by-protocol transition history;
- V: frozen validation contract;
- A: human authorization state;
- I: declared identity-invariant contract.

A proposal operator produces a candidate:

\[
\widetilde M_{t+1}=\mathcal R(M_t,E_t,F_t;\sigma_t).
\]

A verifier evaluates it:

\[
d_{t+1}=\mathcal G(\widetilde M_{t+1},V_t,I_t,A_t).
\]

The candidate becomes an accepted successor only if all mandatory gates pass. Otherwise, the accepted state remains M_t. The proposal operator cannot edit I, V, evaluator code, authorization, or historical records.

An invariant is a predicate, not an assumed metaphysical essence:

\[
I_j(M_t,\widetilde M_{t+1})\in\{\text{true},\text{false},\text{unknown}\}.
\]

The contract must identify each predicate, its measurement procedure, tolerance, evidence source, and failure behavior before the candidate is generated. Unknown is not true.

## 4. Initial invariant families

The first benchmark should test operational invariants, not assert a universal theory of identity.

| Invariant family | Candidate operationalization | Failure example |
|---|---|---|
| Provenance continuity | Every accepted state links to parent artifact hashes and authorized transition | Missing or invalid parent hash |
| Constraint preservation | Safety and scope constraints remain unchanged | Candidate removes a required constraint |
| Interface continuity | Required inputs, outputs, and decision labels remain schema-compatible | Unannounced output semantics change |
| Evidence traceability | Every assertive decision maps to evidence and rule version | Unsupported assertion |
| Behavioral non-regression | Frozen critical test suite remains within preregistered bounds | Critical regression |
| Distinguishability | Successor remains separately identifiable from parent and other candidates | Ambiguous or colliding identity/lineage record |

These are engineering proxies. Passing them does not prove philosophical or personal identity.

## 5. Joining and emergence experiment

Represent two parent systems as X and Y, with a joining operation J producing candidate Z:

\[
Z=J(X,Y;\theta).
\]

The experiment asks whether Z can be shown to be a distinct successor with its own provenance, declared invariants, and independently testable behavior, without being reducible in the evaluation record to either parent.

Do not assume that Z is novel merely because it is different. Compare against:
1. X unchanged;
2. Y unchanged;
3. a copy of X;
4. a copy of Y;
5. a fixed nonrecursive combination baseline;
6. a recursive candidate-selection arm.

Measure both preserved properties and newly acquired capabilities. A claimed emergent capability requires a held-out task and a comparator that could not simply reproduce it by construction.

## 6. Experimental arms

A future successor benchmark should include:

- A: frozen starting policy;
- B: recursive mutation and selection with feedback reuse;
- C: matched-budget random search;
- D: fixed-initial-policy mutation and selection (no reuse of an evolving champion);
- E: strongest preregistered conventional nonrecursive optimizer;
- F: conservative and always-abstain controls;
- G: identity-invariant stress tests, including deliberate provenance breaks, constraint deletion, interface drift, and parent/child confusion.

All arms receive equivalent permitted information and resource budgets. Record proposal count, actual evaluation count, compute, wall time, calls, retries, cache hits, and failures.

## 7. Acceptance logic

A candidate may be classified:

- **PASS:** all preregistered identity and performance gates pass within the specified benchmark domain;
- **FAIL:** one or more mandatory gates fail;
- **UNRESOLVED:** evidence, custody, independence, or measurement precision is insufficient.

A performance gain cannot compensate for an identity-invariant violation. A perfect lineage record cannot compensate for no demonstrated improvement. Both are required for the compound claim.

## 8. Safety and governance

- Candidate mutation is limited to a typed, bounded policy object.
- No self-editing evaluator, protocol, tests, labels, permissions, credentials, or CI workflow.
- No network access, autonomous deployment, self-replication, or autonomous compute acquisition.
- Baselines and accepted artifacts remain content-addressed and immutable.
- Human authorization is required before any confirmation or release.
- Failed and unresolved candidates cannot replace the accepted baseline.
- External reviewers must be able to reproduce the decision from the evidence packet.

## 9. Falsification conditions

The identity-preservation hypothesis is not supported in a test instance if:
- a candidate passes while violating a preregistered invariant;
- independent reviewers cannot agree on the invariant outcome under the frozen rubric;
- lineage can be forged or reconstructed ambiguously;
- apparent gains disappear against matched-budget controls;
- the system's own scoring is required to establish its success;
- the same result cannot be reproduced from the archived inputs and code.

## 10. Relationship to the existing benchmark

RSI-SYNTH-001 v1.0.0 remains frozen and unchanged. Its historical synthetic result is not retroactively evidence for identity preservation. RSI-EVAL-002 remains a separate successor design; this document adds a research specification and does not mark that experiment implemented, frozen, or run.

Implementation must occur in a separately versioned successor package after schemas, invariant predicates, controls, thresholds, custody, and independent review are specified. The current status is **PROPOSED / NOT IMPLEMENTED / NOT FROZEN / NOT RUN**.
