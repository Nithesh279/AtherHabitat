from simulation.temperature import TemperatureSystem

temperature = TemperatureSystem()

print("NORMAL CONDITION")

result = temperature.update()
print(result)


print("\nPOWER FAILURE CONDITION")

result = temperature.update(power_available=False)
print(result)


print("\nCONTINUOUS POWER FAILURE")

for i in range(15):
    result = temperature.update(power_available=False)
    print(result)