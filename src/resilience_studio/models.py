from __future__ import annotations

from dataclasses import dataclass, field
from typing import Dict, List


@dataclass(frozen=True)
class Service:
    name: str
    tier: str
    capacity: int
    error_budget: float


@dataclass(frozen=True)
class Dependency:
    source: str
    target: str
    strength: float


@dataclass(frozen=True)
class FailureMode:
    name: str
    severity: float


@dataclass
class Topology:
    services: List[Service]
    dependencies: List[Dependency]
    failure_modes: List[FailureMode]

    @property
    def service_by_name(self) -> Dict[str, Service]:
        return {svc.name: svc for svc in self.services}

    @property
    def outgoing(self) -> Dict[str, List[Dependency]]:
        graph: Dict[str, List[Dependency]] = {svc.name: [] for svc in self.services}
        for dep in self.dependencies:
            graph.setdefault(dep.source, []).append(dep)
        return graph


@dataclass(frozen=True)
class Injection:
    service: str
    failure_mode: str
    magnitude: float


@dataclass
class Scenario:
    name: str
    objective: str
    injections: List[Injection] = field(default_factory=list)


@dataclass
class ServiceImpact:
    service: str
    saturation: float
    estimated_error_rate: float
    degraded: bool


@dataclass
class SimulationResult:
    scenario: str
    total_blast_radius: int
    aggregate_risk: float
    impacts: List[ServiceImpact]
    notes: List[str]
