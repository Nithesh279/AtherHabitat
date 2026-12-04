from .simulation_engine import SimulationEngine


SCENARIOS = {

    "OXYGEN_LEAK": {
        "duration": 1,
        "oxygen_leak_rate": 60.0,
        "water_leak_rate": 0.0,
        "generation_available": True
    },

    "WATER_SHORTAGE": {
        "duration": 1,
        "oxygen_leak_rate": 0.0,
        "water_leak_rate": 80.0,
        "generation_available": True
    },

    "POWER_FAILURE": {
        "duration": 11,
        "oxygen_leak_rate": 0.0,
        "water_leak_rate": 0.0,
        "generation_available": False
    },

    "MULTIPLE_EMERGENCIES": {
        "duration": 11,
        "oxygen_leak_rate": 6.0,
        "water_leak_rate": 8.0,
        "generation_available": False
    },

    "CO2_SCRUBBER_FAILURE": {
     "duration": 10,
     "oxygen_leak_rate": 0.0,
     "water_leak_rate": 0.0,
     "generation_available": True,
     "co2_scrubber_available": False
},

"TEMPERATURE_CONTROL_FAILURE": {
    "duration": 25,
    "oxygen_leak_rate": 0.0,
    "water_leak_rate": 0.0,
    "generation_available": True,
    "temperature_control_available": False
}

}


def run_scenario(scenario_name):

    if scenario_name not in SCENARIOS:
        raise ValueError("Unknown emergency scenario")

    settings = SCENARIOS[scenario_name]

    engine = SimulationEngine()

    result = None

    for hour in range(settings["duration"]):

        result = engine.step(
    hours=1,
    oxygen_leak_rate=settings["oxygen_leak_rate"],
    water_leak_rate=settings["water_leak_rate"],
    generation_available=settings["generation_available"],
    co2_scrubber_available=settings.get(
        "co2_scrubber_available", True
    ),
    temperature_control_available=settings.get(
        "temperature_control_available", True
    )
)

    return result