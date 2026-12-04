from simulation.power import PowerSystem

power = PowerSystem()

print("NORMAL CONDITION")

result = power.update()
print(result)


print("\nPOWER GENERATION FAILURE")

result = power.update(generation_available=False)
print(result)


print("\nCONTINUOUS POWER FAILURE")

for i in range(12):
    result = power.update(generation_available=False)
    print(result)