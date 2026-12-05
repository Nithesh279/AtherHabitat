import unittest
from simulation.temperature import TemperatureSystem

class TestTemperatureSystem(unittest.TestCase):

    def test_normal_update(self):
        temperature = TemperatureSystem()
        result = temperature.update()

        self.assertIsInstance(result, dict)
        self.assertIn("status", result)

    def test_temperature_status(self):
        temperature = TemperatureSystem()
        result = temperature.update()

        self.assertNotEqual(result["status"], "")

if __name__ == "__main__":
    unittest.main()