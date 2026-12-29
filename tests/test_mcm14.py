import json, tempfile, unittest
from pathlib import Path
from rsi.mcm14 import ABLATIONS, CONDITIONS, make_events, simulate, run

class MCM14Tests(unittest.TestCase):
    def test_deterministic_replay(self):
        self.assertEqual(simulate(make_events(7), "REC"), simulate(make_events(7), "REC"))

    def test_all_conditions(self):
        events = make_events(2, 16)
        for condition in CONDITIONS:
            self.assertEqual(simulate(events, condition)["metrics"]["steps"], 16)

    def test_all_ablations(self):
        events = make_events(1, 16)
        for ablation in ABLATIONS:
            self.assertIn("mean_prediction_error", simulate(events, "REC", (ablation,))["metrics"])

    def test_invalid_condition_and_ablation(self):
        with self.assertRaises(ValueError):
            simulate(make_events(1), "MAGIC")
        with self.assertRaises(ValueError):
            simulate(make_events(1), "REC", ("invented",))

    def test_disruption_exposes_identity_boundary(self):
        events = make_events(9, 24)
        disrupted = simulate(events, "DISRUPT")["metrics"]
        unconstrained = simulate(events, "DISRUPT", ("remove_identity_constraints",))["metrics"]
        self.assertGreater(disrupted["identity_invariant_violations"], 0)
        self.assertEqual(unconstrained["identity_invariant_violations"], 0)

    def test_run_and_claim_boundary(self):
        with tempfile.TemporaryDirectory() as directory:
            config = Path(directory) / "config.json"
            output = Path(directory) / "out.json"
            config.write_text(json.dumps({"experiment_id":"MCM-14","version":"0.1.0","seeds":[3,5],"steps_per_seed":16}))
            result = run(config, output)
            self.assertTrue(output.exists())
            self.assertEqual(result["phenomenal_experience_status"], "NOT_TESTED_NOT_INFERRED")
            self.assertEqual(len(result["results"]), 2)
            self.assertEqual(set(result["results"]["3"]), set(CONDITIONS))

if __name__ == "__main__":
    unittest.main()
