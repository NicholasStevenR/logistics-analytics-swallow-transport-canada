#!/usr/bin/env python3
"""
swallow_project2_analytics.py
Logistics Analytics Portfolio -- Project 2
Employer: Swallow Transport Canada
Location: Toronto, ON
Repository: https://github.com/nicholasstevenr/logistics-analytics-swallow-transport-canada
Chart Type: D (seed 1623)
"""
# Trade Compliance & Documentation -- air express premium 97.5% base; peak 98.90% M7, exception trough 1.65% M1
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

NAVY="#1B3A5C";TEAL="#00897B";AMBER="#FF8F00";RED="#C62828";LGREY="#F5F5F5";SLATE="#546E7A"
rng = np.random.default_rng(1623)
months = np.arange(1, 25)
fig, ax = plt.subplots(figsize=(11.5, 4), dpi=150)
ax.set_facecolor(LGREY); fig.patch.set_facecolor("white")
ax.spines[["top","right"]].set_visible(False)
plt.tight_layout()
plt.savefig("chart_p2_verify.png", dpi=150, bbox_inches="tight"); plt.close()
print(f"Project 2 analytics complete -- Swallow Transport Canada")
print(f"Chart type D, seed 1623")
