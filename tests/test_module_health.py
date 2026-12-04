from simulation.module_health import ModuleHealth

health = ModuleHealth()

print("NORMAL CONDITION")

result = health.update({
    "oxygen": "NORMAL",
    "co2": "NORMAL",
    "water": "NORMAL",
    "power": "NORMAL",
    "temperature": "NORMAL"
})

print(result)


print("\nWARNING CONDITION")

result = health.update({
    "oxygen": "NORMAL",
    "co2": "WARNING",
    "water": "NORMAL",
    "power": "NORMAL",
    "temperature": "NORMAL"
})

print(result)


print("\nCRITICAL CONDITION")

result = health.update({
    "oxygen": "NORMAL",
    "co2": "CRITICAL",
    "water": "NORMAL",
    "power": "NORMAL",
    "temperature": "NORMAL"
})

print(result)