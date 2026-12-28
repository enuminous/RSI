"""Bounded experience-structure simulations; not a model of phenomenal consciousness."""
from __future__ import annotations
from dataclasses import asdict, dataclass
import json
from pathlib import Path
from typing import Any, Iterable

def clamp(x: float) -> float:
    return max(0.0, min(1.0, float(x)))

@dataclass(frozen=True)
class ExperienceState:
    step: int
    attended_channel: str
    sensory_binding: float
    valence: float
    arousal: float
    temporal_continuity: float
    self_model_alignment: float
    uncertainty: float
    prediction_error: float
    report: dict[str, Any]
    def as_dict(self): return asdict(self)

def _num(event, key):
    value = event.get(key, 0.0)
    if isinstance(value, bool) or not isinstance(value, (int, float)):
        raise ValueError(f"event.{key} must be numeric")
    if not 0 <= value <= 1: raise ValueError(f"event.{key} must be in [0, 1]")
    return float(value)

def simulate_episode(events: Iterable[dict[str, Any]], ablations: Iterable[str] = ()):
    events, ablations = list(events), set(ablations)
    allowed = {"no_memory", "no_attention", "no_self_model", "no_affect"}
    if not events: raise ValueError("episode requires at least one event")
    if not ablations <= allowed: raise ValueError(f"unknown ablations: {sorted(ablations - allowed)}")
    for event in events:
        if not isinstance(event, dict) or not isinstance(event.get("channels"), dict) or not event["channels"]:
            raise ValueError("each event requires a non-empty channels object")
        if any(not isinstance(k, str) or not k for k in event["channels"]):
            raise ValueError("channel names must be non-empty strings")
        if any(isinstance(v, bool) or not isinstance(v, (int,float)) or not 0 <= v <= 1 for v in event["channels"].values()):
            raise ValueError("channel salience values must be numeric in [0, 1]")
        for key in ("intensity","novelty","threat","reward","ambiguity"): _num(event,key)

    states, previous_channel, previous_valence = [], None, 0.0
    expected_intensity, previous_signature = 0.5, None
    for step, event in enumerate(events):
        channels = event["channels"]
        attended = sorted(channels)[0] if "no_attention" in ablations else max(channels, key=lambda k:(channels[k],k))
        peak, total = channels[attended], sum(channels.values())
        binding = clamp(peak / max(total, 1e-9))
        intensity, novelty = _num(event,"intensity"), _num(event,"novelty")
        threat, reward, ambiguity = _num(event,"threat"), _num(event,"reward"), _num(event,"ambiguity")
        if "no_affect" in ablations: valence, arousal = 0.0, 0.0
        else:
            valence = clamp(0.5 + 0.5*(reward-threat))
            arousal = clamp(0.55*intensity + 0.30*threat + 0.15*novelty)
        prediction_error = abs(intensity-expected_intensity)
        if "no_memory" in ablations or step == 0: continuity = 0.0 if step == 0 else 0.25
        else:
            continuity = clamp(0.65*float(attended==previous_channel) + 0.35*(1-abs(valence-previous_valence)))
        if "no_self_model" in ablations: alignment, uncertainty = 0.0, 1.0
        else: alignment, uncertainty = clamp(1-prediction_error), clamp(0.5*ambiguity+0.5*prediction_error)
        signature = (attended, round(valence,3), round(arousal,3))
        if previous_signature is not None and signature == previous_signature: continuity = clamp(continuity+0.1)
        report = {
            "attended_channel":attended, "sensory_binding":round(binding,6),
            "valence":round(valence,6), "arousal":round(arousal,6),
            "temporal_continuity":round(continuity,6), "self_model_alignment":round(alignment,6),
            "uncertainty":round(uncertainty,6), "prediction_error":round(prediction_error,6),
            "report_kind":"generated_state_description_not_introspective_evidence"
        }
        states.append(ExperienceState(step,attended,binding,valence,arousal,continuity,alignment,uncertainty,prediction_error,report))
        previous_channel, previous_valence, previous_signature = attended,valence,signature
        expected_intensity = 0.5 if "no_self_model" in ablations else 0.7*intensity+0.3*expected_intensity
    mean = lambda xs: sum(xs)/len(xs)
    metrics = {
        "steps":len(states), "mean_sensory_binding":mean([s.sensory_binding for s in states]),
        "mean_temporal_continuity":mean([s.temporal_continuity for s in states]),
        "mean_self_model_alignment":mean([s.self_model_alignment for s in states]),
        "mean_uncertainty":mean([s.uncertainty for s in states]),
        "mean_prediction_error":mean([s.prediction_error for s in states]),
        "report_arousal_consistency_error":mean([abs(s.report["arousal"]-s.arousal) for s in states]),
        "ablations":sorted(ablations)
    }
    return {"simulation_id":"RSI-EXP-SIM-001","scope":"synthetic experience-structure simulation",
            "phenomenal_experience_status":"NOT_TESTED_NOT_INFERRED",
            "states":[s.as_dict() for s in states],"metrics":metrics}

def run_scenarios(config_path, output_path):
    config = json.loads(Path(config_path).read_text(encoding="utf-8"))
    if config.get("simulation_id") != "RSI-EXP-SIM-001": raise ValueError("unsupported simulation_id")
    results = {}
    for scenario in config.get("scenarios",[]):
        name = scenario["name"]
        if name in results: raise ValueError(f"duplicate scenario: {name}")
        results[name] = simulate_episode(scenario["events"])
    report = {"simulation_id":config["simulation_id"],"version":config["version"],"status":"SIMULATED",
              "phenomenal_experience_status":"NOT_TESTED_NOT_INFERRED","results":results,
              "limitations":["Inputs and transition rules are synthetic and researcher-defined.",
              "Metrics measure simulator consistency, not consciousness.",
              "A generated first-person-style report is not evidence of first-person experience.",
              "No human-subject or real-agent data are included."]}
    Path(output_path).write_text(json.dumps(report,indent=2,sort_keys=True)+"\n",encoding="utf-8")
    return report
