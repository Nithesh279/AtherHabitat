import unittest
from simulation.emergency_coordinator import EmergencyCoordinator


class TestEmergencyCoordinator(unittest.TestCase):

    def test_normal_condition(self):
        emergency = EmergencyCoordinator()

        result = emergency.evaluate({
            "oxygen": "NORMAL",
            "co2": "NORMAL",
            "water": "NORMAL",
            "power": "NORMAL",
            "temperature": "NORMAL"
        })

        self.assertEqual(result["emergency_level"], "NORMAL")

    def test_oxygen_emergency(self):
        emergency = EmergencyCoordinator()

        result = emergency.evaluate({
            "oxygen": "CRITICAL"
        })

        self.assertEqual(result["emergency_level"], "CRITICAL")
        self.assertIn(
            "OXYGEN_SHORTAGE",
            result["active_emergencies"]
        )

    def test_multiple_emergencies(self):
        emergency = EmergencyCoordinator()

        result = emergency.evaluate({
            "oxygen": "CRITICAL",
            "power": "CRITICAL",
            "water": "WARNING"
        })

        self.assertEqual(result["emergency_level"], "CRITICAL")
        self.assertEqual(len(result["active_emergencies"]), 3)

    def test_recovery_stable(self):
        emergency = EmergencyCoordinator()

        result = emergency.recover({
            "oxygen": "NORMAL",
            "co2": "NORMAL",
            "water": "NORMAL",
            "power": "NORMAL",
            "temperature": "NORMAL"
        })

        self.assertEqual(result["recovery_status"], "STABLE")

    def test_recovery_in_progress(self):
        emergency = EmergencyCoordinator()

        result = emergency.recover({
            "oxygen": "NORMAL",
            "co2": "CRITICAL",
            "water": "NORMAL"
        })

        self.assertEqual(result["recovery_status"], "RECOVERING")


if __name__ == "__main__":
    unittest.main()