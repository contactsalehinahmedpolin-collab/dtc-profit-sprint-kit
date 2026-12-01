import unittest
from profit_sprint import UnitEconomicsInput, evaluate_unit_economics


class TestProfitSprint(unittest.TestCase):
    def test_sourcing_wedge_improves_margin_and_lowers_breakeven_roas(self):
        res = evaluate_unit_economics(
            UnitEconomicsInput(
                aov_usd=70.0,
                current_cogs_usd=18.0,
                shipping_fulfillment_usd=6.0,
                target_cpa_usd=25.0,
                monthly_orders=1000,
                sourcing_cogs_reduction_pct=0.40,
            )
        )
        self.assertGreater(
            res["after_sourcing_wedge"]["gross_profit_per_order_usd"],
            res["before_sourcing_wedge"]["gross_profit_per_order_usd"],
        )
        self.assertLess(
            res["after_sourcing_wedge"]["breakeven_roas"],
            res["before_sourcing_wedge"]["breakeven_roas"],
        )
        self.assertAlmostEqual(res["profit_unlock"]["monthly_usd"], 7200.0, places=2)


if __name__ == "__main__":
    unittest.main()
