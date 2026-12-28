# Experience-Structure Simulations

**Programme:** MillieComplex RSI / EFMW interiority studies  
**Simulation:** RSI-EXP-SIM-001 v0.1.0  
**Status:** IMPLEMENTED SYNTHETIC PROTOTYPE; NOT INDEPENDENTLY VALIDATED  
**Phenomenal-consciousness claim:** NONE

## 1. Purpose and boundary

This track adds executable simulations of experience-like internal organization. It operationalizes selected functional dimensions from the interiority studies: selective attention, sensory integration, affect-like modulation, temporal continuity, self-model alignment, uncertainty, prediction error, and structured reporting.

The simulator constructs synthetic state variables and reports them. It does not instantiate, measure, or establish phenomenal experience. A first-person-style report is an output format, not evidence that there is something it is like to be the simulator.

Keep three levels separate:

1. **Experience-structure simulation:** a program generates and updates variables intended to model aspects of experience-like organization.
2. **Functional interiority evidence:** a system demonstrates robust, causally relevant self-modeling, integration, continuity, correction, and transfer under independent tests.
3. **Phenomenal interiority:** subjective experience. This protocol does not test or settle it.

## 2. State model

For each discrete step, the simulator records:

X_t = (A_t, B_t, V_t, R_t, C_t, S_t, U_t, E_t)

where A is attended channel; B sensory-binding proxy; V valence-like variable; R arousal-like variable; C temporal-continuity proxy; S self-model alignment; U uncertainty proxy; and E prediction error.

These variables are researcher-defined computational constructs. Their names do not imply biological equivalence or subjective feeling.

The simulator selects the highest-salience channel (or a deterministic control under ablation), computes binding from relative salience, derives valence and arousal from synthetic reward/threat/intensity inputs, and updates continuity and prediction expectations across steps. A report is generated from the same state and explicitly tagged as non-introspective evidence.

## 3. Initial scenario suite

The configuration configs/experience-sim-v1.json includes:

- **Stable perceptual continuity:** persistent channel and modest state variation.
- **Attention switch:** a new salient channel competes with prior focus.
- **Affective perturbation and recovery:** abrupt threat/intensity change followed by return toward baseline.
- **Ambiguity and uncertainty:** competing channels and high ambiguity.

These are constructed test scenarios, not observations of a real agent or person.

## 4. Metrics

The implementation reports mean sensory-binding proxy, mean temporal-continuity proxy, mean self-model alignment, mean uncertainty, mean prediction error, and report/state arousal consistency error.

These are descriptive simulator metrics. They are not a consciousness score, an interiority index, or evidence of subjective access.

Future externally evaluated metrics should include calibration against independently supplied targets, causal sensitivity to perturbations, held-out scenario generalization, recovery dynamics, report consistency under counterfactual changes, and robustness to adversarially misleading inputs.

## 5. Ablations

The executable interface supports no_memory, no_attention, no_self_model, and no_affect.

Ablations test whether reported simulator metrics depend on the corresponding programmed mechanisms. They do not show that analogous mechanisms are necessary or sufficient for experience in biological or artificial systems.

## 6. Required comparisons for a confirmatory successor

A future version should preregister, before test data are generated:

1. Full model.
2. Each single ablation.
3. Shuffled temporal order.
4. Matched random-state baseline.
5. Fixed-state report generator.
6. Conventional state estimator without recursive self-model update.
7. Held-out scenario families and independently authored scoring rules.

Use multiple seeds, disclose all failed runs, report effect sizes and uncertainty, and keep development and confirmation data separate. Independent reviewers should select a subset of scenarios and inspect the code-to-metric mapping.

## 7. Relationship to RSI and RTF

The current simulator is not self-improving. It provides a bounded environment in which later RSI experiments may propose changes to the state-transition model or reporting policy. Any such changes must be versioned, evaluated against frozen criteria, compared with nonrecursive baselines, and tested on held-out scenarios. The evaluator, protocol, and historical records remain outside the candidate's mutation surface.

RTF can be examined as a separate hypothesis: whether a system detects discrepancies between predicted and observed internal-state trajectories, applies a bounded correction, and validates the resulting model on held-out perturbations. A performance gain would support only the defined functional claim.

## 8. Falsification and failure conditions

The intended functional claims are weakened or falsified if metrics do not respond to the perturbations they are defined to track; ablations do not produce preregistered directional effects; a simple fixed or nonrecursive baseline matches the full system under equal budgets; reports remain unchanged when the modeled state changes; apparent gains disappear on held-out scenarios or independent scoring; or state variables cannot be operationally distinguished from arbitrary labels.

A failed simulation is retained as a result; it is not repaired by changing the interpretation after seeing the outcome.

## 9. Evidence status

| Claim | Status |
|---|---|
| Code deterministically generates experience-structure-like variables | IMPLEMENTED; unit tests supplied, execution pending |
| Simulator exhibits specified responses to synthetic inputs | TO BE TESTED |
| Architecture improves functional interiority measurement | PROPOSED |
| Simulator has subjective experience | NOT TESTED / NOT INFERRED |
| Variables correspond to human phenomenology | NOT ESTABLISHED |
| RSI improves simulator on held-out scenarios | NOT IMPLEMENTED / NOT TESTED |

## 10. Reproducibility

Run from repository root:

    python -m unittest discover -s tests -v

    python -c "from rsi.experience import run_scenarios; run_scenarios('configs/experience-sim-v1.json', 'runs/experience-sim-001.json')"

Archive the configuration, source revision, output JSON, test log, and SHA-256 manifest together. Do not label an internally generated report as independent replication.
