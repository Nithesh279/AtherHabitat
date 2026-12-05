import unittest
from simulation.co2 import CO2System

class TestCO2System(unittest.TestCase):

    def test_normal_update(self):
        co2 = CO2System()
        result = co2.update()

        self.assertEqual(result["co2_level"], 4.8)
        self.assertEqual(result["status"], "NORMAL")

    def test_scrubber_failure(self):
        co2 = CO2System()
        result = co2.update(scrubber_available=False)

        self.assertEqual(result["co2_level"], 5.8)

    def test_power_failure(self):
        co2 = CO2System()
        result = co2.update(power_available=False)

        self.assertEqual(result["co2_level"], 5.8)

    def test_multiple_hours(self):
        co2 = CO2System()
        result = co2.update(hours=2)

        self.assertEqual(result["co2_level"], 4.6)

if __name__ == "__main__":
    unittest.main()