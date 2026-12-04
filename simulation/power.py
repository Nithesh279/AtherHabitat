from .config import (
    BATTERY_INITIAL_LEVEL,
    BATTERY_MAX_CAPACITY,
    POWER_GENERATION_RATE,
    POWER_CONSUMPTION_RATE,
    BATTERY_WARNING_LEVEL,
    BATTERY_CRITICAL_LEVEL
)


class PowerSystem:

    def __init__(self):

        self.battery_level = BATTERY_INITIAL_LEVEL
        self.generation_rate = POWER_GENERATION_RATE
        self.consumption_rate = POWER_CONSUMPTION_RATE
        self.status = "NORMAL"

    def update(self, hours=1, generation_available=True):

        # Power generation
        if generation_available:
            power_generated = self.generation_rate * hours
        else:
            power_generated = 0.0

        # Power consumption
        power_consumed = self.consumption_rate * hours

        # Calculate battery energy
        self.battery_level += (
            power_generated - power_consumed
        )

        # Apply battery capacity limits
        self.battery_level = min(
            self.battery_level,
            BATTERY_MAX_CAPACITY
        )

        self.battery_level = max(
            0.0,
            self.battery_level
        )

        self.battery_level = round(self.battery_level, 2)

        # Check battery condition
        if self.battery_level <= BATTERY_CRITICAL_LEVEL:
            self.status = "CRITICAL"

        elif self.battery_level <= BATTERY_WARNING_LEVEL:
            self.status = "WARNING"

        else:
            self.status = "NORMAL"

        return {
            "battery_level": self.battery_level,
            "power_generated": round(power_generated, 2),
            "power_consumed": round(power_consumed, 2),
            "status": self.status
        }