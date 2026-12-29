"""MCM-14.2: synthetic evaluation with independent ground truth and matched controls.

All data remain researcher-generated. This module tests simulator design, not consciousness.
"""
from __future__ import annotations
from dataclasses import asdict, dataclass
import hashlib, json, random
from pathlib import Path
from typing import Any

@dataclass(frozen=True)
class Event:
    t: int
    identity: str
    target: float
    observation: float
    disturbance: bool = False

def make_episode(seed: int, steps: int = 64) -> list[Event]:
    if steps < 12: raise ValueError("steps must be >= 12")
    rng = random.Random(seed)
    out=[]
    for t in range(steps):
        # Independent latent target; observation is noisy and occasionally corrupted.
        target = 0.5 + 0.28 * __import__("math").sin(t / 7.0) + rng.uniform(-0.04, 0.04)
        disturbance = steps // 2 <= t < steps // 2 + 4
        noise = rng.uniform(-0.10, 0.10)
        observation = max(0.0, min(1.0, target + noise + (0.38 if disturbance else 0.0)))
        out.append(Event(t, "agent-A", target, observation, disturbance))
    return out

def simulate(events: list[Event], mode: str, *, shuffle: bool = False,
             identity_lock: bool = True, feedback: bool = True) -> dict[str, Any]:
    if mode not in ("recursive", "nonrecursive", "fixed"): raise ValueError("unknown mode")
    seq=list(events)
    if shuffle: seq=sorted(seq, key=lambda e: ((e.t * 17) % len(seq), e.t))
    estimate=0.5; anchor=events[0].identity; rows=[]
    for e in seq:
        observed=e.observation if feedback else 0.5
        if mode=="recursive":
            # One-step state update with a fixed gain; no extra data or search budget.
            estimate=0.65*estimate+0.35*observed
        elif mode=="nonrecursive":
            # Matched observation and one arithmetic update, without prior-state recursion.
            estimate=0.65*0.5+0.35*observed
        # fixed mode leaves estimate at its initial value.
        violation=bool(identity_lock and e.identity != anchor)
        rows.append({"event_t":e.t,"estimate":estimate,"ground_truth":e.target,
                     "observation":observed,"abs_external_error":abs(estimate-e.target),
                     "identity_violation":violation,"disturbance":e.disturbance})
    ordered=sorted(rows,key=lambda r:r["event_t"])
    errors=[r["abs_external_error"] for r in rows]
    # Processing-order integrity: fraction of adjacent processed events that advance by one timestamp.
    # This intentionally falls when events are reordered; it is not a subjective-continuity measure.
    continuity=sum(1 for a,b in zip(rows,rows[1:]) if b["event_t"]==a["event_t"]+1)/max(1,len(rows)-1)
    return {"mode":mode,"shuffle":shuffle,"feedback":feedback,"steps":len(rows),
            "mean_external_error":sum(errors)/len(errors),
            "max_external_error":max(errors),
            "temporal_coverage":continuity,
            "identity_violations":sum(r["identity_violation"] for r in rows),
            "rows":rows}

def run(config_path: str|Path, output_path: str|Path) -> dict[str,Any]:
    cfg=json.loads(Path(config_path).read_text())
    seeds=cfg["seeds"]; steps=cfg["steps_per_seed"]
    runs={}
    for seed in seeds:
        ev=make_episode(seed,steps)
        runs[str(seed)]={name:simulate(ev,mode,shuffle=shuf,feedback=fb)
          for name,mode,shuf,fb in [
            ("recursive","recursive",False,True),
            ("matched_nonrecursive","nonrecursive",False,True),
            ("fixed_baseline","fixed",False,True),
            ("recursive_feedback_off","recursive",False,False),
            ("recursive_reordered","recursive",True,True)]}
    metrics={}
    for name in next(iter(runs.values())):
        vals=[runs[str(s)][name]["mean_external_error"] for s in seeds]
        metrics[name]={"mean_external_error":sum(vals)/len(vals),
                       "per_seed":vals}
    payload={"experiment_id":"MCM-14.2","version":"0.2.0","status":"SIMULATED_SYNTHETIC",
      "phenomenal_experience_status":"NOT_TESTED_NOT_INFERRED",
      "physical_mechanism_status":"NOT_ESTABLISHED","config":cfg,"metrics":metrics,"runs":runs,
      "limitations":["Synthetic researcher-authored episodes only.",
      "The latent target is available to the evaluator, not a claim about real internal states.",
      "The recursive and nonrecursive estimators have matched observations and fixed arithmetic updates, but are not compute-profiled on hardware.",
      "Temporal coverage measures event ordering, not subjective continuity.",
      "No causal, biological, physical, or phenomenal inference is licensed."]}
    raw=json.dumps(payload,indent=2,sort_keys=True)+"\n"
    Path(output_path).parent.mkdir(parents=True,exist_ok=True)
    Path(output_path).write_text(raw)
    payload["artifact_sha256"]=hashlib.sha256(raw.encode()).hexdigest()
    return payload
