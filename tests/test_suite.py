import unittest
from pathlib import Path

from resilience_studio.analyzer import RiskAnalyzer
from resilience_studio.cli import main
from resilience_studio.io import load_topology
from resilience_studio.planner import ScenarioPlanner
from resilience_studio.simulator import ScenarioSimulator


class ResilienceStudioTests(unittest.TestCase):
    def test_planner_generates_scenarios(self):
        topology = load_topology("examples/topology.json")
        scenarios = ScenarioPlanner(topology).plan(limit=20)
        names = [s.name for s in scenarios]
        self.assertTrue(any(name.startswith("compound-") for name in names))
        self.assertTrue(any(name.startswith("cascade-") for name in names))
        self.assertTrue(any(name.startswith("single-") for name in names))

    def test_simulation_produces_impacts_and_risk(self):
        topology = load_topology("examples/topology.json")
        scenario = ScenarioPlanner(topology).plan(limit=1)[0]
        result = ScenarioSimulator(topology).simulate(scenario)
        self.assertGreater(result.aggregate_risk, 0)
        self.assertEqual(len(result.impacts), len(topology.services))

    def test_analyzer_assigns_priority(self):
        topology = load_topology("examples/topology.json")
        scenario = ScenarioPlanner(topology).plan(limit=1)[0]
        result = ScenarioSimulator(topology).simulate(scenario)
        assessment = RiskAnalyzer(topology).assess(result)
        self.assertIn(assessment.priority, {"P0", "P1", "P2", "P3"})
        self.assertGreaterEqual(len(assessment.recommendations), 1)

    def test_cli_writes_report(self):
        output = Path("tests_tmp_report.md")
        import sys
        old_argv = sys.argv
        sys.argv = [
            "resilience-studio",
            "--topology",
            "examples/topology.json",
            "--output",
            str(output),
            "--limit",
            "4",
        ]
        try:
            main()
        finally:
            sys.argv = old_argv
        self.assertTrue(output.exists())
        content = output.read_text(encoding="utf-8")
        self.assertIn("Resilience Scenario Studio Report", content)
        output.unlink(missing_ok=True)


if __name__ == "__main__":
    unittest.main()
