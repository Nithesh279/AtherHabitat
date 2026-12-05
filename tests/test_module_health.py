import unittest
from simulation.module_health import ModuleHealth

class TestModuleHealth(unittest.TestCase):

    def test_normal_status(self):
        health = ModuleHealth()

        result = health.update({
            "oxygen": "NORMAL",
            "co2": "NORMAL"
        })

        self.assertEqual(result["overall_status"], "NORMAL")

    def test_critical_status(self):
        health = ModuleHealth()

        result = health.update({
            "oxygen": "CRITICAL"
        })

        self.assertEqual(result["overall_status"], "CRITICAL")

    def test_warning_status(self):
        health = ModuleHealth()

        result = health.update({
            "water": "WARNING"
        })

        self.assertEqual(result["overall_status"], "WARNING")

    def test_module_update(self):
        health = ModuleHealth()

        result = health.update({
            "power": "CRITICAL"
        })

        self.assertEqual(
            result["module_health"]["power"],
            "CRITICAL"
        )

if __name__ == "__main__":
    unittest.main()