from __future__ import annotations

import argparse
from pathlib import Path

from .analyzer import RiskAnalyzer
from .io import load_topology
from .planner import ScenarioPlanner
from .report import to_markdown
from .simulator import ScenarioSimulator


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description="Run resilience scenario planning + simulation")
    parser.add_argument("--topology", required=True, help="Path to topology JSON file")
    parser.add_argument("--output", default="resilience-report.md", help="Path to markdown report output")
    parser.add_argument("--limit", type=int, default=8, help="Maximum number of scenarios to evaluate")
    return parser


def main() -> None:
    args = build_parser().parse_args()
    topology = load_topology(args.topology)

    planner = ScenarioPlanner(topology)
    simulator = ScenarioSimulator(topology)
    analyzer = RiskAnalyzer(topology)

    scenarios = planner.plan(limit=args.limit)
    results = [simulator.simulate(s) for s in scenarios]
    assessments = [analyzer.assess(r) for r in results]

    report = to_markdown(results, assessments)
    Path(args.output).write_text(report, encoding="utf-8")

    print(f"Wrote report: {args.output}")
    print(f"Scenarios evaluated: {len(scenarios)}")


if __name__ == "__main__":
    main()
