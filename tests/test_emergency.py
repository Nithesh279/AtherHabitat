from simulation.emergency_coordinator import EmergencyCoordinator

emergency = EmergencyCoordinator()


print("NORMAL CONDITION")

result = emergency.evaluate({
    "oxygen": "NORMAL",
    "co2": "NORMAL",
    "water": "NORMAL",
    "power": "NORMAL",
    "temperature": "NORMAL"
})

print(result)


print("\nWARNING CONDITION")

result = emergency.evaluate({
    "oxygen": "NORMAL",
    "co2": "WARNING",
    "water": "NORMAL",
    "power": "NORMAL",
    "temperature": "NORMAL"
})

print(result)


print("\nCRITICAL CONDITION")

result = emergency.evaluate({
    "oxygen": "CRITICAL",
    "co2": "WARNING",
    "water": "NORMAL",
    "power": "CRITICAL",
    "temperature": "NORMAL"
})

print(result)