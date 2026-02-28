from __future__ import annotations

from dataclasses import dataclass
from typing import List

from .models import SimulationResult, Topology


@dataclass
class ScenarioAssessment:
    scenario: str
    score: float
    priority: str
    key_findings: List[str]
    recommendations: List[str]


class RiskAnalyzer:
    def __init__(self, topology: Topology) -> None:
        self.topology = topology

    def assess(self, result: SimulationResult) -> ScenarioAssessment:
        critical_count = sum(1 for i in result.impacts if self.topology.service_by_name[i.service].tier == "critical" and i.degraded)
        score = min(
            100.0,
            (result.aggregate_risk * 45)
            + (result.total_blast_radius * 8)
            + (critical_count * 12),
        )

        if score >= 75:
            priority = "P0"
        elif score >= 50:
            priority = "P1"
        elif score >= 30:
            priority = "P2"
        else:
            priority = "P3"

        top_impacts = [i for i in result.impacts if i.degraded][:3]
        findings = [
            f"Blast radius hit {result.total_blast_radius} service(s).",
            f"Aggregate risk index reached {result.aggregate_risk}.",
        ]
        findings.extend(
            f"{impact.service} error-rate projected at {impact.estimated_error_rate:.2%}." for impact in top_impacts
        )

        recommendations: List[str] = []
        for impact in top_impacts:
            svc = self.topology.service_by_name[impact.service]
            if svc.tier == "critical":
                recommendations.append(f"Add aggressive circuit breaking and load shedding for {svc.name}.")
            else:
                recommendations.append(f"Increase retry jitter and backoff limits on dependents of {svc.name}.")

        if result.total_blast_radius >= 3:
            recommendations.append("Introduce dependency isolation cells to cap transitive failures.")

        if not recommendations:
            recommendations.append("Maintain current posture and schedule quarterly resilience drills.")

        return ScenarioAssessment(
            scenario=result.scenario,
            score=round(score, 2),
            priority=priority,
            key_findings=findings,
            recommendations=recommendations,
        )
