from .config import (
    OXYGEN_INITIAL_LEVEL,
    OXYGEN_MAX_CAPACITY,
    OXYGEN_GENERATION_RATE,
    OXYGEN_CONSUMPTION_RATE,
    OXYGEN_WARNING_LEVEL,
    OXYGEN_CRITICAL_LEVEL
)


class OxygenSystem:

    def __init__(self):

        self.oxygen_level = OXYGEN_INITIAL_LEVEL

        self.generation_rate = OXYGEN_GENERATION_RATE

        self.consumption_rate = OXYGEN_CONSUMPTION_RATE

        self.leak_rate = 0.0

        self.status = "NORMAL"


    def update(self, hours=1, leak_rate=0.0, power_available=True):

        self.leak_rate = leak_rate

        # Oxygen generation

        if power_available:
            oxygen_generated = self.generation_rate * hours
        else:
            oxygen_generated = 0.0

        # Oxygen consumption

        oxygen_consumed = self.consumption_rate * hours

        # Oxygen lost through leakage

        oxygen_lost = self.leak_rate * hours

        # Calculate new oxygen level

        self.oxygen_level = (
            self.oxygen_level
            + oxygen_generated
            - oxygen_consumed
            - oxygen_lost
        )

        # Prevent oxygen from exceeding tank capacity

        self.oxygen_level = min(
            self.oxygen_level,
            OXYGEN_MAX_CAPACITY
        )

        # Prevent negative oxygen level

        self.oxygen_level = max(0.0, self.oxygen_level)

        # Check oxygen condition

        if self.oxygen_level <= OXYGEN_CRITICAL_LEVEL:

            self.status = "CRITICAL"

        elif self.oxygen_level <= OXYGEN_WARNING_LEVEL:

            self.status = "WARNING"

        else:

            self.status = "NORMAL"


        return {
            "oxygen_level": round(self.oxygen_level, 2),
            "oxygen_generated": round(oxygen_generated, 2),
            "oxygen_consumed": round(oxygen_consumed, 2),
            "oxygen_lost": round(oxygen_lost, 2),
            "status": self.status
        }