from __future__ import annotations

from collections import deque
from typing import Dict, List, Set

from .models import Scenario, ServiceImpact, SimulationResult, Topology


class ScenarioSimulator:
    """Propagates injected failures through dependency graph with attenuation."""

    def __init__(self, topology: Topology) -> None:
        self.topology = topology

    def simulate(self, scenario: Scenario) -> SimulationResult:
        service_map = self.topology.service_by_name
        graph = self.topology.outgoing

        pressure: Dict[str, float] = {svc.name: 0.0 for svc in self.topology.services}
        queue = deque()

        for inj in scenario.injections:
            if inj.service in pressure:
                pressure[inj.service] += inj.magnitude
                queue.append((inj.service, inj.magnitude))

        visited: Set[tuple[str, str]] = set()
        while queue:
            current, magnitude = queue.popleft()
            for dep in graph.get(current, []):
                edge_key = (current, dep.target)
                if edge_key in visited:
                    continue
                visited.add(edge_key)

                propagated = magnitude * dep.strength * 0.65
                if propagated < 0.05:
                    continue
                pressure[dep.target] += propagated
                queue.append((dep.target, propagated))

        impacts: List[ServiceImpact] = []
        notes: List[str] = []
        for service, raw in pressure.items():
            svc = service_map[service]
            saturation = min(raw, 2.0)
            estimated_error_rate = min(saturation * 0.12, 1.0)
            degraded = estimated_error_rate > max(svc.error_budget * 4, 0.03)
            if degraded:
                notes.append(f"{service} exceeded budget tolerance under scenario load.")
            impacts.append(
                ServiceImpact(
                    service=service,
                    saturation=round(saturation, 3),
                    estimated_error_rate=round(estimated_error_rate, 4),
                    degraded=degraded,
                )
            )

        blast_radius = sum(1 for i in impacts if i.degraded)
        aggregate_risk = round(
            sum(i.estimated_error_rate * (1.5 if service_map[i.service].tier == "critical" else 1.0) for i in impacts),
            4,
        )

        return SimulationResult(
            scenario=scenario.name,
            total_blast_radius=blast_radius,
            aggregate_risk=aggregate_risk,
            impacts=sorted(impacts, key=lambda i: i.estimated_error_rate, reverse=True),
            notes=notes,
        )
