import json

from simulation.simulation_engine import SimulationEngine


# Initialize simulation
engine = SimulationEngine()

# Run one simulation step
result = engine.step()

# Convert Python dictionary into JSON
json_result = json.dumps(result, indent=4)

print("===== ATHERHABITAT JSON OUTPUT =====")

print(json_result)