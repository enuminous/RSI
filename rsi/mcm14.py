""""MCM-14 synthetic recursive interior-state simulator.
This models operational proxies only; it is not a model or test of phenomenal experience.
"""
from __future__ import annotations
from dataclasses import asdict, dataclass
import hashlib, json, random
from pathlib import Path
from typing import Any

CONDITIONS = ("BASE", "REC", "DISRUPT", "FEEDBACK_OFF")
ABLATIONS = ("remove_identity_constraints", "remove_recursive_update", "shuffle_temporal_order", "remove_cross_channel_binding", "fixed_state_baseline", "matched_budget_nonrecursive_estimator")

@dataclass(frozen=True)
class Event:
    channels: dict[str, float]
    intensity: float
    novelty: float
    threat: float
    reward: float
    ambiguity: float
    disturbance: float = 0.0

@dataclass(frozen=True)
class State:
    step: int
    condition: str
    attended_channel: str
    binding: float
    continuity: float
    self_model_alignment: float
    uncertainty: float
    prediction_error: float
    internal_external_error: float
    invariant_violation: bool
    recovered: bool
    report: dict[str, Any]

def _unit(x: float) -> float:
    return max(0.0, min(1.0, float(x)))

def _validate_event(raw: dict[str, Any]) -> Event:
    if not isinstance(raw, dict): raise ValueError("each event must be an object")
    channels = raw.get("channels")
    if not isinstance(channels, dict) or not channels: raise ValueError("event requires non-empty channels")
    for k, v in channels.items():
        if not isinstance(k, str) or not k or isinstance(v, bool) or not isinstance(v, (int,float)) or not 0 <= v <= 1:
            raise ValueError("channel names must be non-empty and salience numeric in [0,1]")
    values = {}
    for key in ("intensity", "novelty", "threat", "reward", "ambiguity", "disturbance"):
        v = raw.get(key, 0.0)
        if isinstance(v, bool) or not isinstance(v, (int,float)) or not 0 <= v <= 1:
            raise ValueError(f"event.{key} must be numeric in [0,1]")
        values[key] = float(v)
    return Event({k:float(v) for k,v in channels.items()}, **values)

def make_events(seed: int, n: int = 48) -> list[Event]:
    """Create deterministic, known-ground-truth synthetic episodes with a disturbance window."""
    if n < 8: raise ValueError("n must be at least 8")
    rng = random.Random(seed); events=[]
    names=("vision", "audition", "interoception", "context")
    for t in range(n):
        phase = (t // 12) % len(names)
        weights = {c: 0.08 + rng.random()*0.12 for c in names}
        weights[names[phase]] = 0.68 + rng.random()*0.25
        total=sum(weights.values()); weights={k:v/total for k,v in weights.items()}
        disturbance = 0.85 if n//2 <= t < n//2+3 else 0.0
        intensity = _unit(0.45 + 0.18*rng.random() + 0.25*disturbance)
        events.append(Event(weights,intensity,rng.random(),_unit(.1+.75*disturbance),rng.random(),_unit(.1+.65*disturbance),disturbance))
    return events

def simulate(events: list[Event], condition: str, ablations: tuple[str,...]=()) -> dict[str,Any]:
    if condition not in CONDITIONS: raise ValueError(f"condition must be one of {CONDITIONS}")
    if not events: raise ValueError("at least one event required")
    if set(ablations)-set(ABLATIONS): raise ValueError("unknown ablation")
    sequence=list(events)
    if "shuffle_temporal_order" in ablations: sequence=list(reversed(sequence))
    states=[]; prev_channel=None; prev_intensity=.5; identity_anchor=None; recovery_steps=None
    for t,e in enumerate(sequence):
        if condition=="DISRUPT" and len(sequence)//2 <= t < len(sequence)//2+3:
            e=Event({**{k:1-v for k,v in e.channels.items()}, "unknown_intrusion":0.99},e.intensity,e.novelty,e.threat,e.reward,e.ambiguity,1.0)
        if condition=="FEEDBACK_OFF" and t >= len(sequence)//2:
            observed_channels={k:sum(e.channels.values())/len(e.channels) for k in e.channels}
            observed_intensity=prev_intensity
        else:
            observed_channels=e.channels; observed_intensity=e.intensity
        if "fixed_state_baseline" in ablations:
            attended=sorted(observed_channels)[0]; binding=0.0
        else:
            attended=max(observed_channels,key=lambda k:(observed_channels[k],k))
            binding=max(observed_channels.values())/sum(observed_channels.values())
            if "remove_cross_channel_binding" in ablations: binding=0.0
        pred=prev_intensity if condition in ("BASE","FEEDBACK_OFF") or "remove_recursive_update" in ablations else .7*prev_intensity+.3*observed_intensity
        pe=abs(observed_intensity-pred)
        if condition=="BASE" or "remove_recursive_update" in ablations or "matched_budget_nonrecursive_estimator" in ablations:
            alignment=_unit(1-abs(observed_intensity-.5)); continuity=float(attended==prev_channel) if t else 0.0
        else:
            alignment=_unit(1-pe)
            continuity=_unit(.7*float(attended==prev_channel)+.3*(1-pe)) if t else 0.0
        if condition=="FEEDBACK_OFF" and t>=len(sequence)//2: alignment*=.75
        if condition=="DISRUPT" and e.disturbance: alignment*=.35
        if "remove_identity_constraints" in ablations: identity_anchor=None; violation=False
        else:
            if identity_anchor is None: identity_anchor=attended
            violation=(attended not in names_for_identity())
        uncertainty=_unit(.5*e.ambiguity+.5*pe)
        external_error=abs(observed_channels.get(attended,0.0)-max(observed_channels.values()))
        recovered=(condition=="DISRUPT" and t>len(sequence)//2+2 and alignment>=.65 and recovery_steps is None)
        if recovered: recovery_steps=t-(len(sequence)//2+2)
        report={"summary":"synthetic state estimate","condition":condition,"step":t,"confidence":round(1-uncertainty,6),"not_introspective_evidence":True}
        states.append(State(t,condition,attended,round(binding,6),round(continuity,6),round(alignment,6),round(uncertainty,6),round(pe,6),round(external_error,6),violation,recovered,report))
        prev_channel=attended; prev_intensity=observed_intensity
    mean=lambda key:sum(getattr(s,key) for s in states)/len(states)
    metrics={"steps":len(states),"mean_binding":round(mean("binding"),6),"mean_continuity":round(mean("continuity"),6),"mean_self_model_alignment":round(mean("self_model_alignment"),6),"mean_uncertainty":round(mean("uncertainty"),6),"mean_prediction_error":round(mean("prediction_error"),6),"mean_internal_external_error":round(mean("internal_external_error"),6),"identity_invariant_violations":sum(s.invariant_violation for s in states),"recovery_step_offset":recovery_steps,"condition":condition,"ablations":list(ablations)}
    return {"states":[asdict(s) for s in states],"metrics":metrics}

def names_for_identity() -> tuple[str,...]:
    return ("vision", "audition", "interoception", "context")

def run(config_path: str|Path, output_path: str|Path) -> dict[str,Any]:
    config=json.loads(Path(config_path).read_text(encoding="utf-8"))
    if config.get("experiment_id")!="MCM-14" or config.get("version")!="0.1.0": raise ValueError("unsupported MCM-14 configuration")
    seeds=config.get("seeds",[11,23,47]); n=config.get("steps_per_seed",48)
    if not seeds or any(isinstance(s,bool) or not isinstance(s,int) for s in seeds): raise ValueError("seeds must be non-empty integers")
    results={}
    for seed in seeds:
        events=make_events(seed,n)
        results[str(seed)]={condition:simulate(events,condition) for condition in CONDITIONS}
    ablations={name:simulate(make_events(seeds[0],n),"REC",(name,))["metrics"] for name in ABLATIONS}
    payload={"experiment_id":"MCM-14","version":"0.1.0","status":"SIMULATED_SYNTHETIC","phenomenal_experience_status":"NOT_TESTED_NOT_INFERRED","physical_mechanism_status":"NOT_ESTABLISHED","config":config,"results":results,"ablations":ablations,"limitations":["All inputs and transition rules are synthetic and researcher-defined.","Metrics are functional proxies, not measures of subjective experience.","No real agent, human-subject, biological, or physical data are included.","This deterministic toy simulator does not establish causality or generalization.","The conditions are illustrative comparisons, not a preregistered confirmatory experiment."]}
    encoded=json.dumps(payload,indent=2,sort_keys=True)+"\n"; Path(output_path).parent.mkdir(parents=True,exist_ok=True); Path(output_path).write_text(encoded,encoding="utf-8")
    payload["artifact_sha256"]=hashlib.sha256(encoded.encode()).hexdigest()
    return payload
