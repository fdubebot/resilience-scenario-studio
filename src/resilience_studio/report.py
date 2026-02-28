from __future__ import annotations

from datetime import datetime, UTC
from typing import List

from .analyzer import ScenarioAssessment
from .models import SimulationResult


def to_markdown(results: List[SimulationResult], assessments: List[ScenarioAssessment]) -> str:
    now = datetime.now(UTC).isoformat()
    lines = [
        "# Resilience Scenario Studio Report",
        "",
        f"Generated at: `{now}`",
        "",
    ]

    by_scenario = {a.scenario: a for a in assessments}
    for result in results:
        assessment = by_scenario[result.scenario]
        lines.extend(
            [
                f"## {result.scenario}",
                f"- Priority: **{assessment.priority}**",
                f"- Score: **{assessment.score}**",
                f"- Blast radius: **{result.total_blast_radius}**",
                f"- Aggregate risk: **{result.aggregate_risk}**",
                "",
                "### Key Findings",
            ]
        )
        lines.extend([f"- {item}" for item in assessment.key_findings])
        lines.append("")
        lines.append("### Recommendations")
        lines.extend([f"- {item}" for item in assessment.recommendations])
        lines.append("")

    return "\n".join(lines)
