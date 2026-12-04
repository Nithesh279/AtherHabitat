# AtherHabitat – Simulation Integration Format

## 1. Purpose

This document explains how the Member 2 Simulation Engine communicates with the FastAPI backend developed by Member 3.

## 2. Python Import

```python
from simulation.simulation_engine import SimulationEngine

engine = SimulationEngine()
```

## 3. Run Simulation

```python
result = engine.step()
```

The step method updates all life-support systems and returns the simulation results.

## 4. JSON Conversion

```python
import json

json_result = json.dumps(result, indent=4)
```

## 5. Simulation Output Structure

The simulation returns:

- simulation_time
- systems
  - oxygen
  - co2
  - water
  - power
  - temperature
- module_health
- emergency

## 6. Emergency Information

The emergency coordinator returns:

- emergency_level
- active_emergencies
- recommended_actions

Possible emergency levels:

- NORMAL
- WARNING
- CRITICAL

## 7. Available Simulation Controls

The simulation engine supports:

| Parameter | Purpose |
|---|---|
| hours | Simulation duration |
| oxygen_leak_rate | Oxygen leakage |
| water_leak_rate | Water leakage |
| generation_available | Power generation availability |
| co2_scrubber_available | CO₂ scrubber availability |
| temperature_control_available | Temperature-control availability |

## 8. Integration Example

```python
from simulation.simulation_engine import SimulationEngine

engine = SimulationEngine()

result = engine.step(
    hours=1,
    oxygen_leak_rate=0,
    water_leak_rate=0,
    generation_available=True
)

print(result)
```

## 9. Responsibilities

Member 2:
- Develops simulation calculations.
- Monitors life-support systems.
- Detects emergencies.
- Recommends emergency actions.
- Provides simulation results.

Member 3:
- Develops FastAPI endpoints.
- Connects simulation results to the backend.
- Integrates the React dashboard.
- Handles database storage.

## 10. Important Note

All simulation values are hypothetical demonstration values. They are not validated engineering specifications for an actual Mars habitat.