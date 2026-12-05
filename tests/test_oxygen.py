import unittest
from simulation.oxygen import OxygenSystem


class TestOxygenSystem(unittest.TestCase):

    def test_normal_update(self):
        oxygen = OxygenSystem()
        result = oxygen.update()

        self.assertEqual(result["oxygen_level"], 80.5)
        self.assertEqual(result["status"], "NORMAL")

    def test_oxygen_leak(self):
        oxygen = OxygenSystem()
        result = oxygen.update(leak_rate=60)

        self.assertEqual(result["oxygen_level"], 20.5)
        self.assertEqual(result["status"], "CRITICAL")

    def test_power_unavailable(self):
        oxygen = OxygenSystem()
        result = oxygen.update(power_available=False)

        self.assertEqual(result["oxygen_level"], 78.5)

    def test_two_hour_update(self):
        oxygen = OxygenSystem()
        result = oxygen.update(hours=2)

        self.assertEqual(result["oxygen_level"], 81.0)


if __name__ == "__main__":
    unittest.main()