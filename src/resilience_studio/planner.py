from __future__ import annotations

from itertools import combinations
from typing import List

from .models import FailureMode, Injection, Scenario, Topology


class ScenarioPlanner:
    """Generates increasing-complexity resilience scenarios from topology."""

    def __init__(self, topology: Topology) -> None:
        self.topology = topology

    def plan(self, limit: int = 8) -> List[Scenario]:
        critical = [s for s in self.topology.services if s.tier.lower() == "critical"]
        modes = sorted(self.topology.failure_modes, key=lambda m: m.severity, reverse=True)

        scenarios: List[Scenario] = []

        # 1) Targeted single-critical-service drills.
        for svc in critical:
            mode = self._pick_mode(modes, "partial_outage")
            scenarios.append(
                Scenario(
                    name=f"single-{svc.name}-{mode.name}",
                    objective=f"Validate graceful degradation when {svc.name} experiences {mode.name}.",
                    injections=[Injection(service=svc.name, failure_mode=mode.name, magnitude=mode.severity)],
                )
            )

        # 2) Dependency-chain cascade drills.
        for dep in sorted(self.topology.dependencies, key=lambda d: d.strength, reverse=True):
            mode = self._pick_mode(modes, "latency_spike")
            scenarios.append(
                Scenario(
                    name=f"cascade-{dep.source}-to-{dep.target}",
                    objective=f"Assess transitive impact when {dep.source} degrades and propagates to {dep.target}.",
                    injections=[
                        Injection(service=dep.source, failure_mode=mode.name, magnitude=max(mode.severity, dep.strength))
                    ],
                )
            )

        # 3) Compound failures for high-novelty chaos exercises.
        for a, b in combinations(critical[:4], 2):
            severe = modes[0] if modes else FailureMode(name="partial_outage", severity=0.8)
            medium = modes[min(1, len(modes) - 1)] if modes else FailureMode(name="latency_spike", severity=0.6)
            scenarios.append(
                Scenario(
                    name=f"compound-{a.name}-{b.name}",
                    objective=f"Stress multi-region style failure by simultaneously impacting {a.name} and {b.name}.",
                    injections=[
                        Injection(service=a.name, failure_mode=severe.name, magnitude=severe.severity),
                        Injection(service=b.name, failure_mode=medium.name, magnitude=medium.severity),
                    ],
                )
            )

        return scenarios[:limit]

    @staticmethod
    def _pick_mode(modes: List[FailureMode], preferred: str) -> FailureMode:
        for mode in modes:
            if mode.name == preferred:
                return mode
        return modes[0] if modes else FailureMode(name="generic_failure", severity=0.7)
