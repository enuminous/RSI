# MCM-14 Simulator — Implementation and Run Protocol

**Version:** 0.1.0  
**Status:** implemented synthetic demonstrator; 6 local tests passed; one five-seed synthetic run summarized  
**Phenomenal-experience status:** NOT TESTED / NOT INFERRED

## Run

From the repository root, using Python 3.10+ and the standard library only:

```bash
python -m unittest discover -s tests -v
python -m rsi mcm14 --out results/MCM14-SIM-001.json
```

Optional configuration override:

```bash
python -m rsi mcm14 --config configs/mcm-14-v1.json --out results/MCM14-SIM-001.json
```

## Implementation

- `rsi/mcm14.py`: deterministic synthetic event generator, state transition simulator, condition runner, metric aggregation, and JSON artifact writer.
- `configs/mcm-14-v1.json`: five deterministic seeds, 48 steps per seed, four conditions, and six ablations.
- `tests/test_mcm14.py`: deterministic replay, all conditions, all ablations, identity-boundary disruption, invalid inputs, and artifact generation.
- `results/MCM14-SIM-001-summary.json`: published aggregate summary from five seeds; the SHA-256 of the full local output is recorded there.

Conditions:
- `BASE`: ordinary state tracking.
- `REC`: recursive state prediction/update.
- `DISRUPT`: controlled channel-boundary intrusion during the perturbation window.
- `FEEDBACK_OFF`: external feedback is replaced with a stale/neutral estimate in the second half.

Ablations:
- remove identity constraints;
- remove recursive update;
- shuffle temporal order (implemented as deterministic reversal);
- remove cross-channel binding;
- fixed-state baseline;
- matched-budget nonrecursive estimator (represented by a nonrecursive update ablation in this toy implementation).

## Interpretation

This is a deliberately small synthetic demonstrator. It makes the proposed mechanisms executable and tests the simulator's own deterministic behavior. It does not establish that recursive self-observation improves a real agent, does not validate the source diagram's metaphysical or physical motifs, and does not measure subjective experience.

The generated values are consequences of researcher-authored transition rules and synthetic inputs. They are not independent evidence for the hypotheses encoded in those rules. The five seeds are reproducibility checks within the same synthetic generator, not independent replications.

The next research stage is a preregistered implementation using independently authored scenarios, a genuinely matched-budget nonrecursive estimator, held-out custody, and externally reviewed metric definitions.

## Initial synthetic demonstration

The five-seed run produced higher mean self-model-alignment proxy in REC than BASE under the simulator's own transition rules (0.951646 versus 0.933298). The disruption condition produced 15 identity-boundary violations across the five episodes. These observations are descriptive checks of the implemented toy rules, not evidence that recursion improves a real system. In particular, the temporal-order reversal ablation did not reduce the alignment proxy, a useful warning that the current metric/transition design is not yet discriminating enough. A stronger, independently authored scenario set and preregistered evaluation are required.
