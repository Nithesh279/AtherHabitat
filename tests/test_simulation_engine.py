from simulation.simulation_engine import SimulationEngine


engine = SimulationEngine()


print("===== ATHerHABITAT SIMULATION =====")

print("\nNORMAL SIMULATION")

result = engine.step()

print(result)


print("\nOXYGEN LEAK EMERGENCY")

result = engine.step(oxygen_leak_rate=60)

print(result)


print("\nPOWER GENERATION FAILURE")

result = engine.step(generation_available=False)

print(result)