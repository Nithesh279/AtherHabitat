from simulation.co2 import CO2System

co2 = CO2System()

print("NORMAL CONDITION")

result = co2.update()
print(result)


print("\nPOWER FAILURE CONDITION")

result = co2.update(power_available=False)
print(result)


print("\nCONTINUOUS POWER FAILURE")

for i in range(10):
    result = co2.update(power_available=False)
    print(result)