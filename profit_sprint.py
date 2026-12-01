#!/usr/bin/env python3
"""
DTC Profit Sprint Kit — Profit-Per-Order & China Sourcing Wedge Calculator

Models unit economics for supplement & DTC e-commerce brands:
- Gross margin & contribution margin per order
- Break-even ROAS & max allowable CPA
- Direct China factory sourcing COGS reduction impact (30%-50% wedge)
- 30-day Profit Sprint annual profit unlock projection
"""
from __future__ import annotations

import argparse
import json
from dataclasses import asdict, dataclass


@dataclass
class UnitEconomicsInput:
    aov_usd: float
    current_cogs_usd: float
    shipping_fulfillment_usd: float
    payment_fee_pct: float = 0.029
    payment_fee_fixed_usd: float = 0.30
    target_cpa_usd: float = 22.0
    monthly_orders: int = 1000
    sourcing_cogs_reduction_pct: float = 0.35


def evaluate_unit_economics(inp: UnitEconomicsInput) -> dict:
    payment_fee = inp.aov_usd * inp.payment_fee_pct + inp.payment_fee_fixed_usd
    variable_cost_now = inp.current_cogs_usd + inp.shipping_fulfillment_usd + payment_fee
    gross_profit_now = inp.aov_usd - variable_cost_now
    gross_margin_now = gross_profit_now / inp.aov_usd if inp.aov_usd > 0 else 0.0
    contribution_now = gross_profit_now - inp.target_cpa_usd
    breakeven_roas_now = inp.aov_usd / gross_profit_now if gross_profit_now > 0 else float("inf")

    new_cogs = inp.current_cogs_usd * (1.0 - inp.sourcing_cogs_reduction_pct)
    cogs_saved_per_order = inp.current_cogs_usd - new_cogs
    gross_profit_after = gross_profit_now + cogs_saved_per_order
    gross_margin_after = gross_profit_after / inp.aov_usd if inp.aov_usd > 0 else 0.0
    contribution_after = gross_profit_after - inp.target_cpa_usd
    breakeven_roas_after = inp.aov_usd / gross_profit_after if gross_profit_after > 0 else float("inf")

    monthly_profit_unlock = cogs_saved_per_order * inp.monthly_orders
    annual_profit_unlock = monthly_profit_unlock * 12

    return {
        "inputs": asdict(inp),
        "before_sourcing_wedge": {
            "gross_profit_per_order_usd": round(gross_profit_now, 2),
            "gross_margin_pct": round(gross_margin_now * 100, 1),
            "contribution_per_order_usd": round(contribution_now, 2),
            "breakeven_roas": round(breakeven_roas_now, 2),
        },
        "after_sourcing_wedge": {
            "new_cogs_usd": round(new_cogs, 2),
            "cogs_saved_per_order_usd": round(cogs_saved_per_order, 2),
            "gross_profit_per_order_usd": round(gross_profit_after, 2),
            "gross_margin_pct": round(gross_margin_after * 100, 1),
            "contribution_per_order_usd": round(contribution_after, 2),
            "breakeven_roas": round(breakeven_roas_after, 2),
        },
        "profit_unlock": {
            "monthly_usd": round(monthly_profit_unlock, 2),
            "annual_usd": round(annual_profit_unlock, 2),
        },
    }


def main():
    p = argparse.ArgumentParser(description="DTC Profit-Per-Order & China Sourcing Wedge Calculator")
    p.add_argument("--aov", type=float, default=68.0, help="Average order value (USD)")
    p.add_argument("--cogs", type=float, default=16.5, help="Current landed unit COGS (USD)")
    p.add_argument("--shipping", type=float, default=6.5, help="Shipping & pick-pack cost (USD)")
    p.add_argument("--cpa", type=float, default=24.0, help="Blended customer acquisition cost (USD)")
    p.add_argument("--orders", type=int, default=1200, help="Monthly order volume")
    p.add_argument("--reduction", type=float, default=0.35, help="Factory sourcing COGS reduction (0.30-0.50)")
    p.add_argument("--json", action="store_true", help="Output raw JSON")
    args = p.parse_args()

    result = evaluate_unit_economics(
        UnitEconomicsInput(
            aov_usd=args.aov,
            current_cogs_usd=args.cogs,
            shipping_fulfillment_usd=args.shipping,
            target_cpa_usd=args.cpa,
            monthly_orders=args.orders,
            sourcing_cogs_reduction_pct=args.reduction,
        )
    )
    if args.json:
        print(json.dumps(result, indent=2))
        return

    b = result["before_sourcing_wedge"]
    a = result["after_sourcing_wedge"]
    u = result["profit_unlock"]
    print("=== DTC PROFIT SPRINT · UNIT ECONOMICS MODEL ===")
    print(f"Before Wedge : Gross Profit ${b['gross_profit_per_order_usd']}/order ({b['gross_margin_pct']}%) | Net Contrib ${b['contribution_per_order_usd']} | BE ROAS {b['breakeven_roas']}x")
    print(f"After Wedge  : Gross Profit ${a['gross_profit_per_order_usd']}/order ({a['gross_margin_pct']}%) | Net Contrib ${a['contribution_per_order_usd']} | BE ROAS {a['breakeven_roas']}x")
    print(f"Profit Unlock: +${u['monthly_usd']:,.2f}/mo (+${u['annual_usd']:,.2f}/yr) from COGS compression alone")


if __name__ == "__main__":
    main()
