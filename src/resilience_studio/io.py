from __future__ import annotations

import json
from pathlib import Path

from .models import Dependency, FailureMode, Service, Topology


def load_topology(path: str) -> Topology:
    payload = json.loads(Path(path).read_text(encoding="utf-8"))

    services = [Service(**item) for item in payload.get("services", [])]
    dependencies = [Dependency(**item) for item in payload.get("dependencies", [])]
    failure_modes = [FailureMode(**item) for item in payload.get("failure_modes", [])]

    if not services:
        raise ValueError("Topology must include at least one service.")
    if not failure_modes:
        raise ValueError("Topology must include at least one failure mode.")

    return Topology(services=services, dependencies=dependencies, failure_modes=failure_modes)
