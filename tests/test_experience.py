import json, tempfile, unittest
from pathlib import Path
from rsi.experience import run_scenarios, simulate_episode

EVENTS = [
 {"channels":{"vision":.8,"sound":.2},"intensity":.7,"novelty":.5,"threat":.1,"reward":.4,"ambiguity":.2},
 {"channels":{"vision":.7,"sound":.3},"intensity":.6,"novelty":.2,"threat":0,"reward":.5,"ambiguity":.1},
 {"channels":{"vision":.2,"sound":.9},"intensity":.9,"novelty":.8,"threat":.7,"reward":0,"ambiguity":.6}
]
class ExperienceSimulationTests(unittest.TestCase):
 def test_deterministic_and_claim_boundary(self):
  a,b=simulate_episode(EVENTS),simulate_episode(EVENTS)
  self.assertEqual(a,b)
  self.assertEqual(a["phenomenal_experience_status"],"NOT_TESTED_NOT_INFERRED")
  self.assertEqual(a["metrics"]["steps"],3)
 def test_attention_tracks_salience(self):
  r=simulate_episode(EVENTS)
  self.assertEqual(r["states"][0]["attended_channel"],"vision")
  self.assertEqual(r["states"][2]["attended_channel"],"sound")
 def test_memory_ablation(self):
  self.assertGreater(simulate_episode(EVENTS)["metrics"]["mean_temporal_continuity"],
                     simulate_episode(EVENTS,["no_memory"])["metrics"]["mean_temporal_continuity"])
 def test_self_model_ablation(self):
  m=simulate_episode(EVENTS,["no_self_model"])["metrics"]
  self.assertEqual(m["mean_self_model_alignment"],0)
  self.assertEqual(m["mean_uncertainty"],1)
 def test_bad_input(self):
  with self.assertRaises(ValueError): simulate_episode([dict(EVENTS[0],intensity=2)])
 def test_config_runner(self):
  with tempfile.TemporaryDirectory() as d:
   p,q=Path(d)/"in.json",Path(d)/"out.json"
   p.write_text(json.dumps({"simulation_id":"RSI-EXP-SIM-001","version":"0.1.0","scenarios":[{"name":"x","events":EVENTS}]}))
   self.assertEqual(run_scenarios(p,q)["status"],"SIMULATED")
   self.assertTrue(q.exists())
if __name__=="__main__": unittest.main()
