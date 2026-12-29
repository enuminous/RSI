# MCM-14.2 — Measurement and Control Repair

**Status:** synthetic evaluation implementation; execution pending CI.  
**Phenomenal experience:** NOT TESTED / NOT INFERRED.

## Why this successor exists

MCM-14.1 exposed weaknesses in its own metrics: the feedback-off condition could appear to improve prediction while alignment deteriorated; the purported matched-budget nonrecursive ablation reused essentially the same scoring rule; identity violations were inferred from an unfamiliar channel label; and temporal reversal was not a meaningful test of temporal continuity.

MCM-14.2 retains the original MCM-14 implementation and adds a separately versioned evaluator.

## Design

- Each event has a latent synthetic target and a noisy observation. The evaluator scores estimates against the latent target, not against the observation used to generate the estimate.
- Recursive and nonrecursive estimators receive the same observation sequence and use fixed arithmetic updates. The nonrecursive comparator resets its prior term on each event. This is a transparent algorithmic comparator, not a hardware-profiled compute-equivalence claim.
- Identity violations require a change in an explicit identity token, not merely an unfamiliar input channel.
- Reordered processing preserves event timestamps; temporal coverage is computed against the event-time sequence.
- Feedback-off replaces observations with a neutral value while scoring against the same latent target. This makes the loss of external correspondence visible.

## Run

```bash
python -m unittest discover -s tests -v
python -c "from rsi.mcm14_2 import run; run('configs/mcm-14-2.json','results/MCM14-2-SIM-001.json')"
```

## Interpretation limits

The latent target is known because this is a synthetic test harness. It is not an externally measured internal state in a real agent. Results can validate code behavior and expose metric pathologies, but cannot establish consciousness, subjective experience, physical mechanisms, or generalization. Five seeds are repeated draws from one researcher-authored generator, not independent replications.

MCM-14.2 is a measurement repair and a better-controlled toy comparison, not a confirmatory experiment. Independent scenario authorship, blinded custody, preregistered thresholds, and external review remain future requirements.
