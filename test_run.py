from simulation.oxygen import OxygenSystem

oxygen = OxygenSystem()

print("NORMAL CONDITION")

result = oxygen.update()

print(result)


print("\nOXYGEN LEAK CONDITION")

result = oxygen.update(leak_rate=5)

print(result)


print("\nPOWER FAILURE CONDITION")

result = oxygen.update(power_available=False)

print(result)