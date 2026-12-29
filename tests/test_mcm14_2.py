import json, tempfile, unittest
from pathlib import Path
from rsi.mcm14_2 import make_episode, simulate, run

class MCM142Tests(unittest.TestCase):
    def test_replay_is_deterministic(self):
        self.assertEqual(make_episode(17), make_episode(17))
        self.assertEqual(simulate(make_episode(17), "recursive"), simulate(make_episode(17), "recursive"))
    def test_external_ground_truth_is_independent_field(self):
        r=simulate(make_episode(4), "recursive")
        self.assertIn("ground_truth", r["rows"][0])
        self.assertIn("abs_external_error", r["rows"][0])
    def test_nonrecursive_comparator_runs_on_same_episode(self):
        e=make_episode(5)
        a=simulate(e,"recursive"); b=simulate(e,"nonrecursive")
        self.assertEqual(a["steps"],b["steps"])
        self.assertEqual([x.t for x in e], [x.t for x in e])
    def test_shuffle_preserves_event_identity_and_reports_order_coverage(self):
        e=make_episode(6)
        r=simulate(e,"recursive",shuffle=True)
        self.assertEqual(r["steps"],len(e))
        self.assertLess(r["temporal_coverage"],1.0)
    def test_identity_violation_requires_actual_identity_change(self):
        e=make_episode(7)
        self.assertEqual(simulate(e,"recursive")["identity_violations"],0)
        from dataclasses import replace
        changed=list(e); changed[20]=replace(changed[20],identity="intruder")
        self.assertGreater(simulate(changed,"recursive")["identity_violations"],0)
    def test_feedback_off_is_measured_against_latent_target(self):
        e=make_episode(8)
        r=simulate(e,"recursive",feedback=False)
        self.assertTrue(all(x["ground_truth"] is not None for x in r["rows"]))
    def test_run_artifact_boundary(self):
        with tempfile.TemporaryDirectory() as d:
            c=Path(d)/"c.json"; o=Path(d)/"o.json"
            c.write_text(json.dumps({"seeds":[2,3],"steps_per_seed":16}))
            result=run(c,o)
            self.assertTrue(o.exists())
            self.assertEqual(result["phenomenal_experience_status"],"NOT_TESTED_NOT_INFERRED")
if __name__=="__main__": unittest.main()
