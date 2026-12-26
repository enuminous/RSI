# OM-I Residual-Zero Audit Gate for MillieComplex RSI

**Status:** PROPOSED / NOT IMPLEMENTED / NOT CERTIFIED  
**Applies to:** Future identity-invariant RSI successor experiments  
**Does not amend:** RSI-SYNTH-001 v1.0.0

## 1. Purpose

OM-I supplies an external-evidence gate for claims made by MillieComplex. A system's internal PASS is a benchmark decision, not independent certification. The Coscentienti process is defined here as an independent audit workflow, not as an existing certification authority or completed audit.

## 2. Residual definition

Before testing, define the finite evaluation domain D, contradiction relation C, scoring function S, tolerance policy ε, and measurement precision. Define a residual vector:

\[
r(D)=(r_1,r_2,\ldots,r_n)
\]

where each component corresponds to a preregistered contradiction, discrepancy, or invariant violation. The aggregate residual rule must be fixed before data are opened.

The label R=0 may be used only when every required residual component is exactly zero under the declared formal representation and evaluation procedure. If the method uses floating-point arithmetic, rounding, confidence intervals, sampling, or a detection threshold, report those limitations explicitly. Zero observed errors, statistical non-significance, and proven mathematical zero are not equivalent.

## 3. Mandatory evidence conditions

1. **Disclosure:** datasets, provenance, licenses, transformations, exclusions, code, versions, and scoring definitions are inspectable by the auditor.
2. **Contradiction specification:** contradiction classes, conflict resolution, denominators, missing-data handling, and score calculations are explicit and frozen.
3. **Error accounting:** report false assertions, false negatives, abstentions, coverage, uncertainty, and error denominators; do not relabel observed zero as universal zero.
4. **Controlled protocol:** record calibration, environment, version, seeds, resource budgets, and all deviations.
5. **Independence:** disclose training and evaluation overlap, shared sources, common model families, shared prompts, evaluator dependencies, and conflicts of interest. Independence is assessed, not presumed from different agent names.
6. **External audit:** an auditor not responsible for designing or selecting the candidate reconstructs the result, challenges assumptions, reruns the scoring, and records exceptions.

## 4. Independent-agent protocol

At least two evaluation agents must receive the same frozen task specification and equivalent permitted evidence, while their independence conditions are documented. The auditor must examine whether their data, model lineage, training exposure, retrieval corpus, prompts, scoring code, or human supervision create common-mode failure.

Agreement is evidence of reproducibility only to the extent that independence and shared-bias risks have been addressed. Agreement alone does not establish truth.

## 5. Coscentienti audit record

Each audit packet must contain:

- protocol identifier, version, and hash;
- candidate and baseline artifact hashes;
- dataset manifest and custody attestations;
- contradiction and scoring specification;
- agent identity and independence disclosures;
- execution logs and resource accounting;
- per-case outputs and residual vector;
- replay instructions and environment manifest;
- auditor findings, exceptions, and signed disposition.

The auditor may return PASS, FAIL, or UNRESOLVED. The auditor must not be required to return a favorable result. An audit that cannot reject a claim is not independent.

## 6. Disposition vocabulary

- **R>0:** one or more defined residuals remain.
- **R→0:** residuals decrease or converge but are not all zero.
- **R=0 (domain-bounded):** all specified residual components are zero under the frozen protocol, with the exact domain and computational semantics stated.
- **UNRESOLVED:** insufficient evidence, incomplete custody, uncertain independence, or inadequate measurement precision.

A domain-bounded R=0 result does not establish universal correctness, legal admissibility, regulatory approval, or recognition as a legal measurement standard. Those require separate institutional and jurisdiction-specific determinations.

## 7. No self-certification

The candidate system cannot authoritatively certify its own residual-zero status. It may generate evidence and propose a disposition. Only the independent audit process can issue the audit finding, and only within the declared scope.

## 8. Current status

No independent Coscentienti audit is claimed by this specification. No OM-I residual-zero result or legal certification is claimed. This document defines proposed controls for a future experiment.
