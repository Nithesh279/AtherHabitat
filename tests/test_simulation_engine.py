import unittest
from simulation.simulation_engine import SimulationEngine


class TestSimulationEngine(unittest.TestCase):

    def test_engine_initialization(self):
        engine = SimulationEngine()
        self.assertEqual(engine.simulation_time, 0)

    def test_normal_simulation(self):
        engine = SimulationEngine()
        result = engine.step()

        self.assertEqual(result["simulation_time"], 1)
        self.assertIn("systems", result)

    def test_all_five_systems(self):
        engine = SimulationEngine()
        result = engine.step()

        expected = [
            "oxygen", "co2", "water",
            "power", "temperature"
        ]

        for system in expected:
            self.assertIn(system, result["systems"])

    def test_emergency_output(self):
        engine = SimulationEngine()
        result = engine.step()

        self.assertIn("emergency", result)

    def test_recovery_output(self):
        engine = SimulationEngine()
        result = engine.step()

        self.assertIn("recovery", result)
        self.assertIn(
            "recovery_status",
            result["recovery"]
        )
        self.assertIn(
            "recovery_actions",
            result["recovery"]
        )

    def test_simulation_time(self):
        engine = SimulationEngine()
        result = engine.step(hours=3)

        self.assertEqual(result["simulation_time"], 3)


if __name__ == "__main__":
    unittest.main()