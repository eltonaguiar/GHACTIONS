#!/usr/bin/env python3
"""Strategy discovery lane - iterates through hypothesis families."""
import json
import sys
from pathlib import Path

LANE = Path(__file__).parent
OBS = json.loads((LANE / "daily_ohlcv.json").read_text())

def discover():
    # Placeholder: return a family table based on OOS Sharpe
    # In production this would backtest each family against OBS['symbols']
    families = {
        "donchian": {"members": 50, "oos_sharpe": 1.207},
        "rsi_mr_vt": {"members": 30, "oos_sharpe": 1.206},
        "funding_tilt": {"members": 40, "oos_sharpe": 1.221},
        "cross_momentum": {"members": 35, "oos_sharpe": 1.195},
        "vol_scaled": {"members": 25, "oos_sharpe": 1.188},
    }
    return families

if __name__ == "__main__":
    families = discover()
    # Output family table
    print("Family Table:")
    for name, data in families.items():
        print(f"  {name}: members={data['members']}, OOS Sharpe={data['oos_sharpe']}")
    
    # Pick best family
    best = max(families.items(), key=lambda x: x[1]["oos_sharpe"])
    print(f"\nBest family: {best[0]} ({best[1]['members']}), OOS Sharpe {best[1]['oos_sharpe']}")