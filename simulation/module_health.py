class ModuleHealth:

    def __init__(self):

        self.modules = {
            "oxygen": "NORMAL",
            "co2": "NORMAL",
            "water": "NORMAL",
            "power": "NORMAL",
            "temperature": "NORMAL"
        }

        self.overall_status = "NORMAL"

    def update(self, system_status):

        # Update individual module health
        for module, status in system_status.items():

            if module in self.modules:
                self.modules[module] = status

        # Calculate overall colony status
        if "CRITICAL" in self.modules.values():

            self.overall_status = "CRITICAL"

        elif "WARNING" in self.modules.values():

            self.overall_status = "WARNING"

        else:

            self.overall_status = "NORMAL"

        return {
            "module_health": self.modules.copy(),
            "overall_status": self.overall_status
        }