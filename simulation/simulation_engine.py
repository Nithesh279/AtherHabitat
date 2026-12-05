from .oxygen import OxygenSystem
from .co2 import CO2System
from .water import WaterSystem
from .power import PowerSystem
from .temperature import TemperatureSystem
from .module_health import ModuleHealth
from .emergency_coordinator import EmergencyCoordinator


class SimulationEngine:

    def __init__(self):

        # Initialize life-support systems
        self.oxygen = OxygenSystem()
        self.co2 = CO2System()
        self.water = WaterSystem()
        self.power = PowerSystem()
        self.temperature = TemperatureSystem()

        # Initialize monitoring systems
        self.health = ModuleHealth()
        self.emergency = EmergencyCoordinator()

        self.simulation_time = 0

    def step(
        self,
        hours=1,
        oxygen_leak_rate=0.0,
        water_leak_rate=0.0,
        generation_available=True,
        co2_scrubber_available=True,
        temperature_control_available=True
    ):

        # Check available power
        power_available = (
            self.power.battery_level > 0
            or generation_available
        )

        # Update oxygen
        oxygen_result = self.oxygen.update(
            hours=hours,
            leak_rate=oxygen_leak_rate,
            power_available=power_available
        )

        # Update CO2
        co2_result = self.co2.update(
            hours=hours,
            power_available=power_available,
            scrubber_available=co2_scrubber_available
        )

        # Update water
        water_result = self.water.update(
            hours=hours,
            leak_rate=water_leak_rate,
            power_available=power_available
        )

        # Update power
        power_result = self.power.update(
            hours=hours,
            generation_available=generation_available
        )

        # Update temperature
        temperature_result = self.temperature.update(
            hours=hours,
            power_available=power_available,
            control_available=temperature_control_available
        )

        # Collect system statuses
        system_status = {
            "oxygen": oxygen_result["status"],
            "co2": co2_result["status"],
            "water": water_result["status"],
            "power": power_result["status"],
            "temperature": temperature_result["status"]
        }

        # Update module health
        health_result = self.health.update(system_status)

        # Evaluate emergencies
        emergency_result = self.emergency.evaluate(system_status)

        # Evaluate recovery
        recovery_result = self.emergency.recover(system_status)

        # Update simulation time
        self.simulation_time += hours

        # Return simulation results
        return {
            "simulation_time": self.simulation_time,

            "systems": {
                "oxygen": oxygen_result,
                "co2": co2_result,
                "water": water_result,
                "power": power_result,
                "temperature": temperature_result
            },

            "module_health": health_result,

            "emergency": emergency_result,

            "recovery": recovery_result
        }