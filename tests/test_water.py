from simulation.water import WaterSystem

water = WaterSystem()

print("NORMAL CONDITION")

result = water.update()
print(result)


print("\nWATER LEAK CONDITION")

result = water.update(leak_rate=1.0)
print(result)


print("\nPOWER FAILURE CONDITION")

result = water.update(power_available=False)
print(result)