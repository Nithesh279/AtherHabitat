from simulation.scenarios import run_scenario


scenarios = [
    "OXYGEN_LEAK",
    "WATER_SHORTAGE",
    "POWER_FAILURE",
    "MULTIPLE_EMERGENCIES",
    "CO2_SCRUBBER_FAILURE",
    "TEMPERATURE_CONTROL_FAILURE"
]


for scenario in scenarios:

    print("\n================================")
    print("SCENARIO:", scenario)
    print("================================")

    result = run_scenario(scenario)

    print("Simulation Time:", result["simulation_time"])

    print("System Status:")

    for system, data in result["systems"].items():
        print(system, ":", data["status"])

    print("\nEmergency Level:")
    print(result["emergency"]["emergency_level"])

    print("\nDetected Emergencies:")
    print(result["emergency"]["active_emergencies"])

    print("\nRecommended Actions:")
    print(result["emergency"]["recommended_actions"])