from .config import (
    CO2_INITIAL_LEVEL,
    CO2_MAX_CAPACITY,
    CO2_PRODUCTION_RATE,
    CO2_REMOVAL_RATE,
    CO2_WARNING_LEVEL,
    CO2_CRITICAL_LEVEL
)


class CO2System:

    def __init__(self):
        self.co2_level = CO2_INITIAL_LEVEL
        self.production_rate = CO2_PRODUCTION_RATE
        self.removal_rate = CO2_REMOVAL_RATE
        self.status = "NORMAL"

    def update(self, hours=1, power_available=True, scrubber_available=True):

        # CO2 production
        co2_produced = self.production_rate * hours

        # CO2 removal
        if power_available and scrubber_available:
            co2_removed = self.removal_rate * hours
        else:
            co2_removed = 0.0

        # Calculate new CO2 level
        self.co2_level += co2_produced - co2_removed

        # Prevent negative values
        self.co2_level = max(0.0, self.co2_level)

        # Round CO2 level
        self.co2_level = round(self.co2_level, 2)

        # Check CO2 condition
        if self.co2_level >= CO2_CRITICAL_LEVEL:
            self.status = "CRITICAL"

        elif self.co2_level >= CO2_WARNING_LEVEL:
            self.status = "WARNING"

        else:
            self.status = "NORMAL"

        return {
            "co2_level": self.co2_level,
            "co2_produced": round(co2_produced, 2),
            "co2_removed": round(co2_removed, 2),
            "status": self.status
        }