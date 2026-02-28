# Resilience Scenario Studio

A reliability engineering toolkit to design, simulate, and score complex failure drills across service topologies.

## Features
- Dependency-aware service topology modeling
- Multi-step scenario generation (single-service, dependency-chain, and compound drills)
- Impact simulation with transitive propagation
- Risk scoring and mitigation recommendations
- Markdown report generation via CLI

## Quickstart

```bash
python -m resilience_studio.cli --topology examples/topology.json --output report.md
```

## Input format
`topology.json`:

```json
{
  "services": [
    {"name": "api", "tier": "critical", "capacity": 1000, "error_budget": 0.01},
    {"name": "db", "tier": "critical", "capacity": 1200, "error_budget": 0.005}
  ],
  "dependencies": [
    {"source": "api", "target": "db", "strength": 0.9}
  ],
  "failure_modes": [
    {"name": "latency_spike", "severity": 0.6},
    {"name": "partial_outage", "severity": 0.85}
  ]
}
```

## Development

```bash
PYTHONPATH=src python3 -m unittest discover -s tests -p 'test_*.py' -v
```
