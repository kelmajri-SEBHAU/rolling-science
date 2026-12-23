import importlib.util
from pathlib import Path
import unittest

ROOT = Path(__file__).resolve().parents[1]


def load_script(name: str, filename: str):
    spec = importlib.util.spec_from_file_location(name, ROOT / "scripts" / filename)
    module = importlib.util.module_from_spec(spec)
    assert spec and spec.loader
    spec.loader.exec_module(module)
    return module


class Unit3ModelTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.model = load_script("unit3_model", "symbiotic_training_unit3.py")

    def test_unit3_first_step_matches_claimed_rounded_values(self):
        e = self.model.state(1, self.model.P_E, self.model.DELTA_E, self.model.T_E)
        d = self.model.state(1, self.model.P_D, self.model.DELTA_D, self.model.T_D)
        self.assertAlmostEqual(e["remaining"], 92.0, places=8)
        self.assertAlmostEqual(e["harm_load"], 8.0, places=8)
        self.assertAlmostEqual(d["remaining"], 98.5, places=8)
        self.assertAlmostEqual(d["harm_load"], 1.5, places=8)

    def test_unit3_cumulative_time_comparison(self):
        e6 = self.model.state(6, self.model.P_E, self.model.DELTA_E, self.model.T_E)
        d6 = self.model.state(6, self.model.P_D, self.model.DELTA_D, self.model.T_D)
        e7 = self.model.state(7, self.model.P_E, self.model.DELTA_E, self.model.T_E)
        d7 = self.model.state(7, self.model.P_D, self.model.DELTA_D, self.model.T_D)
        self.assertLess(e6["expected_days"], d6["expected_days"])
        self.assertGreater(e7["expected_days"], d7["expected_days"])

    def test_unit3_year_probability_is_not_remaining_balance(self):
        d = self.model.state(365, self.model.P_D, self.model.DELTA_D, self.model.T_D)
        self.assertAlmostEqual(100 * d["probability"], 6.1842208802, places=6)
        self.assertAlmostEqual(d["remaining"], 0.4019982214, places=6)


class Unit4ModelTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.model = load_script("unit4_model", "symbiotic_training_unit4.py")

    def test_unit4_written_formula_values(self):
        m = self.model.metrics(6.0)
        self.assertAlmostEqual(m["R"], 4.0)
        self.assertAlmostEqual(m["T"], 4.8)
        self.assertAlmostEqual(m["L"], 1.2)
        self.assertAlmostEqual(m["H"], 1.2)
        self.assertAlmostEqual(m["U_H"], 16.04)
        self.assertAlmostEqual(m["U_A"], 9.6)

    def test_unit4_unconstrained_written_formula_at_b10(self):
        m = self.model.metrics(10.0)
        self.assertAlmostEqual(m["H"], 18.0)
        self.assertAlmostEqual(m["U_H"], 23.4)
        self.assertAlmostEqual(m["U_A"], 16.0)


if __name__ == "__main__":
    unittest.main()
