import json
import math
import unittest
from pathlib import Path
from analysis import compute

class TestResearchResults(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.data=json.loads((Path(__file__).resolve().parent/"inputs.json").read_text())
        cls.r=compute(cls.data)
    def test_debt_reconciliation(self):
        d=self.r["debt"]
        self.assertAlmostEqual(d["lambda"], -.0876, places=4)
        self.assertAlmostEqual(d["interest_growth_pp"], -3.16, places=2)
        self.assertAlmostEqual(d["implied_residual_pp"], .56, places=2)
        self.assertAlmostEqual(d["net_change_pp"], -.70, places=2)
        self.assertAlmostEqual(d["interest_growth_pp"]+d["primary_deficit_pp"]+d["implied_residual_pp"],d["net_change_pp"])
    def test_investment(self):
        for row in self.data["investment"]:
            self.assertAlmostEqual(row["private_pct"]+row["public_pct"],row["total_pct"])
        self.assertAlmostEqual(self.r["investment"]["public_share_of_investment_ratio_increase_pct"],96.8,places=1)
    def test_ak(self):
        a=self.r["ak"]
        self.assertAlmostEqual(a["required_B"],.4722,places=4)
        self.assertAlmostEqual(a["historical_physical_output_capital_ratio"],.1134,places=4)
        self.assertAlmostEqual(a["multiple"],4.16,places=2)
    def test_solow(self):
        s=self.r["solow"]
        self.assertAlmostEqual(s["historical"]["steady_state_output_gain_pct"],44.2,places=1)
        self.assertAlmostEqual(s["historical"]["initial_aggregate_growth_continuous_pct"],1.91,places=2)
        self.assertAlmostEqual(s["alternative_capital_share"]["initial_aggregate_growth_continuous_pct"],3.00,places=2)
        self.assertAlmostEqual(s["zero_technology_growth"]["initial_aggregate_growth_continuous_pct"],4.64,places=2)
