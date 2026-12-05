class EmergencyCoordinator:

    def __init__(self):

        self.emergency_level = "NORMAL"
        self.active_emergencies = []
        self.recommended_actions = []

        # Recovery tracking
        self.recovery_status = "STABLE"
        self.recovery_actions = []

    def evaluate(self, system_status):

        self.active_emergencies = []
        self.recommended_actions = []

        # Oxygen emergency
        if system_status.get("oxygen") == "CRITICAL":
            self.active_emergencies.append("OXYGEN_SHORTAGE")
            self.recommended_actions.append(
                "Activate backup oxygen supply"
            )

        elif system_status.get("oxygen") == "WARNING":
            self.active_emergencies.append("LOW_OXYGEN")
            self.recommended_actions.append(
                "Conserve oxygen and monitor oxygen levels"
            )

        # CO2 emergency
        if system_status.get("co2") == "CRITICAL":
            self.active_emergencies.append("CO2_ACCUMULATION")
            self.recommended_actions.append(
                "Activate backup CO2 scrubber"
            )

        elif system_status.get("co2") == "WARNING":
            self.active_emergencies.append("HIGH_CO2")
            self.recommended_actions.append(
                "Increase CO2 removal and monitor air quality"
            )

        # Water emergency
        if system_status.get("water") == "CRITICAL":
            self.active_emergencies.append("WATER_SHORTAGE")
            self.recommended_actions.append(
                "Start emergency water conservation"
            )

        elif system_status.get("water") == "WARNING":
            self.active_emergencies.append("LOW_WATER")
            self.recommended_actions.append(
                "Reduce water consumption"
            )

        # Power emergency
        if system_status.get("power") == "CRITICAL":
            self.active_emergencies.append("POWER_FAILURE")
            self.recommended_actions.append(
                "Activate backup power and shed non-essential loads"
            )

        elif system_status.get("power") == "WARNING":
            self.active_emergencies.append("LOW_BATTERY")
            self.recommended_actions.append(
                "Conserve battery energy"
            )

        # Temperature emergency
        if system_status.get("temperature") == "CRITICAL":
            self.active_emergencies.append("TEMPERATURE_CRITICAL")
            self.recommended_actions.append(
                "Activate backup temperature control"
            )

        elif system_status.get("temperature") == "WARNING":
            self.active_emergencies.append("TEMPERATURE_WARNING")
            self.recommended_actions.append(
                "Monitor habitat temperature and adjust control"
            )

        # Determine overall emergency level
        if any(
            system_status.get(module) == "CRITICAL"
            for module in [
                "oxygen", "co2", "water", "power", "temperature"
            ]
        ):
            self.emergency_level = "CRITICAL"

        elif any(
            system_status.get(module) == "WARNING"
            for module in [
                "oxygen", "co2", "water", "power", "temperature"
            ]
        ):
            self.emergency_level = "WARNING"

        else:
            self.emergency_level = "NORMAL"

        return {
            "emergency_level": self.emergency_level,
            "active_emergencies": self.active_emergencies.copy(),
            "recommended_actions": self.recommended_actions.copy()
        }

    # Emergency recovery mechanism
    def recover(self, system_status):

        self.recovery_actions = []

        for module, status in system_status.items():

            if status == "NORMAL":
                self.recovery_actions.append(
                    module.upper() + " system recovered"
                )

        if all(
            status == "NORMAL"
            for status in system_status.values()
        ):
            self.recovery_status = "STABLE"

        else:
            self.recovery_status = "RECOVERING"

        return {
            "recovery_status": self.recovery_status,
            "recovery_actions": self.recovery_actions.copy()
        }