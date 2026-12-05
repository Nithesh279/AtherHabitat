import unittest
from simulation.water import WaterSystem

class TestWaterSystem(unittest.TestCase):

    def test_normal_update(self):
        water = WaterSystem()
        result = water.update()

        self.assertEqual(result["status"], "NORMAL")

    def test_water_leak(self):
        water = WaterSystem()
        result = water.update(leak_rate=10)

        self.assertLess(
            result["water_level"],
            100
        )

if __name__ == "__main__":
    unittest.main()