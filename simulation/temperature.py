from .config import (
    TEMPERATURE_INITIAL,
    TEMPERATURE_TARGET,
    EXTERNAL_TEMPERATURE,
    TEMPERATURE_CONTROL_RATE,
    TEMPERATURE_DRIFT_RATE,
    TEMPERATURE_WARNING_LOW,
    TEMPERATURE_WARNING_HIGH,
    TEMPERATURE_CRITICAL_LOW,
    TEMPERATURE_CRITICAL_HIGH
)


class TemperatureSystem:

    def __init__(self):

        self.temperature = TEMPERATURE_INITIAL
        self.status = "NORMAL"

    def update(self, hours=1, power_available=True, control_available=True):

        if power_available and control_available:

            # Heating or cooling toward target temperature
            difference = TEMPERATURE_TARGET - self.temperature

            if difference > 0:
                change = min(
                    difference,
                    TEMPERATURE_CONTROL_RATE * hours
                )

            elif difference < 0:
                change = max(
                    difference,
                    -TEMPERATURE_CONTROL_RATE * hours
                )

            else:
                change = 0.0

            self.temperature += change

        else:

            # Temperature moves toward external temperature
            if self.temperature > EXTERNAL_TEMPERATURE:
                self.temperature -= TEMPERATURE_DRIFT_RATE * hours

        self.temperature = round(self.temperature, 2)

        # Check temperature condition
        if (
            self.temperature <= TEMPERATURE_CRITICAL_LOW
            or self.temperature >= TEMPERATURE_CRITICAL_HIGH
        ):
            self.status = "CRITICAL"

        elif (
            self.temperature <= TEMPERATURE_WARNING_LOW
            or self.temperature >= TEMPERATURE_WARNING_HIGH
        ):
            self.status = "WARNING"

        else:
            self.status = "NORMAL"

        return {
            "temperature": self.temperature,
            "target_temperature": TEMPERATURE_TARGET,
            "status": self.status
        }