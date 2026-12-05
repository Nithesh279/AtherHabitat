import unittest
from simulation.power import PowerSystem

class TestPowerSystem(unittest.TestCase):

    def test_normal_update(self):
        power = PowerSystem()
        result = power.update()

        self.assertIsInstance(result, dict)
        self.assertIn("status", result)

    def test_power_status(self):
        power = PowerSystem()
        result = power.update()

        self.assertNotEqual(result["status"], "")

if __name__ == "__main__":
    unittest.main()