from .config import (
    WATER_INITIAL_LEVEL,
    WATER_MAX_CAPACITY,
    WATER_RECYCLING_RATE,
    WATER_CONSUMPTION_RATE,
    WATER_WARNING_LEVEL,
    WATER_CRITICAL_LEVEL
)


class WaterSystem:

    def __init__(self):

        self.water_level = WATER_INITIAL_LEVEL
        self.recycling_rate = WATER_RECYCLING_RATE
        self.consumption_rate = WATER_CONSUMPTION_RATE
        self.status = "NORMAL"

    def update(self, hours=1, leak_rate=0.0, power_available=True):

        # Water recycling
        if power_available:
            water_recycled = self.recycling_rate * hours
        else:
            water_recycled = 0.0

        # Water consumption
        water_consumed = self.consumption_rate * hours

        # Water lost through leakage
        water_lost = leak_rate * hours

        # Calculate new water level
        self.water_level += (
            water_recycled
            - water_consumed
            - water_lost
        )

        # Apply storage limits
        self.water_level = min(
            self.water_level,
            WATER_MAX_CAPACITY
        )

        self.water_level = max(0.0, self.water_level)

        # Check water condition
        if self.water_level <= WATER_CRITICAL_LEVEL:
            self.status = "CRITICAL"

        elif self.water_level <= WATER_WARNING_LEVEL:
            self.status = "WARNING"

        else:
            self.status = "NORMAL"

        return {
            "water_level": round(self.water_level, 2),
            "water_recycled": round(water_recycled, 2),
            "water_consumed": round(water_consumed, 2),
            "water_lost": round(water_lost, 2),
            "status": self.status
        }