# ============================================
# Renewable Energy Production Analysis
# Author: Myat Noe Wai
# For: LFX Women in Energy Open Source Programme
# ============================================

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import matplotlib.patches as mpatches
import os

# ─────────────────────────────────────────
# 1. DATA
# ─────────────────────────────────────────

np.random.seed(42)
months = ["Jan","Feb","Mar","Apr","May","Jun",
          "Jul","Aug","Sep","Oct","Nov","Dec"]

data = {
    "Month":     months,
    "Solar_MW":  np.round(np.random.uniform(120, 400, 12), 2),
    "Wind_MW":   np.round(np.random.uniform(200, 500, 12), 2),
    "Hydro_MW":  np.round(np.random.uniform(150, 350, 12), 2),
    "Demand_MW": np.round(np.random.uniform(600, 1100, 12), 2),
}

df = pd.DataFrame(data)

# ─────────────────────────────────────────
# 2. OOP CLASS
# ─────────────────────────────────────────

class EnergyAnalyzer:
    def __init__(self, dataframe):
        self.df = dataframe.copy()
        self._process()

    def _process(self):
        self.df["Total_Renewable_MW"] = (
            self.df["Solar_MW"] + self.df["Wind_MW"] + self.df["Hydro_MW"]
        )
        self.df["Supply_Deficit_MW"] = (
            self.df["Demand_MW"] - self.df["Total_Renewable_MW"]
        )
        self.df["Renewable_Coverage_%"] = np.round(
            (self.df["Total_Renewable_MW"] / self.df["Demand_MW"]) * 100, 2
        )

    def summary(self):
        print("=" * 55)
        print("   RENEWABLE ENERGY PRODUCTION ANALYSIS REPORT")
        print("=" * 55)
        print(self.df[["Month","Total_Renewable_MW",
                        "Demand_MW","Renewable_Coverage_%"]].to_string(index=False))
        print("\n── Descriptive Statistics ──")
        print(self.df[["Solar_MW","Wind_MW","Hydro_MW",
                        "Total_Renewable_MW"]].describe().round(2))

    def best_month(self):
        idx = self.df["Total_Renewable_MW"].idxmax()
        row = self.df.loc[idx]
        print(f"\n✅ Best Month  : {row['Month']} ({row['Total_Renewable_MW']} MW)")

    def worst_month(self):
        idx = self.df["Supply_Deficit_MW"].idxmax()
        row = self.df.loc[idx]
        print(f"⚠️  Max Deficit : {row['Month']} ({row['Supply_Deficit_MW']:.2f} MW shortfall)")

    def save_csv(self, path="energy_report.csv"):
        self.df.to_csv(path, index=False)
        print(f"\n💾 CSV saved → {path}")

    def plot(self, save_path="energy_dashboard.png"):
        fig, axes = plt.subplots(2, 2, figsize=(14, 9))
        fig.suptitle("Renewable Energy Dashboard — 2024",
                     fontsize=15, fontweight="bold", color="#1a1a2e")
        fig.patch.set_facecolor("#f8f9fa")

        c = {"Solar":"#f4a261","Wind":"#457b9d","Hydro":"#2a9d8f"}

        # Stacked bar
        ax1 = axes[0,0]
        ax1.bar(self.df["Month"], self.df["Solar_MW"], label="Solar", color=c["Solar"])
        ax1.bar(self.df["Month"], self.df["Wind_MW"],  label="Wind",  color=c["Wind"],
                bottom=self.df["Solar_MW"])
        ax1.bar(self.df["Month"], self.df["Hydro_MW"], label="Hydro", color=c["Hydro"],
                bottom=self.df["Solar_MW"]+self.df["Wind_MW"])
        ax1.set_title("Monthly Production (MW)", fontweight="bold")
        ax1.set_ylabel("MW"); ax1.legend()
        ax1.tick_params(axis='x', rotation=45)

        # Line: supply vs demand
        ax2 = axes[0,1]
        ax2.plot(self.df["Month"], self.df["Total_Renewable_MW"],
                 marker="o", color="#2a9d8f", linewidth=2, label="Renewable")
        ax2.plot(self.df["Month"], self.df["Demand_MW"],
                 marker="s", color="#e63946", linewidth=2,
                 linestyle="--", label="Demand")
        ax2.fill_between(self.df["Month"],
                         self.df["Total_Renewable_MW"],
                         self.df["Demand_MW"], alpha=0.15, color="#e63946")
        ax2.set_title("Supply vs Demand", fontweight="bold")
        ax2.set_ylabel("MW"); ax2.legend()
        ax2.tick_params(axis='x', rotation=45)

        # Coverage %
        ax3 = axes[1,0]
        bar_colors = ["#2a9d8f" if v>=100 else "#e63946"
                      for v in self.df["Renewable_Coverage_%"]]
        ax3.bar(self.df["Month"], self.df["Renewable_Coverage_%"], color=bar_colors)
        ax3.axhline(100, color="gray", linestyle="--", linewidth=1)
        ax3.set_title("Renewable Coverage %", fontweight="bold")
        ax3.set_ylabel("%")
        ax3.tick_params(axis='x', rotation=45)
        ax3.legend(handles=[
            mpatches.Patch(color="#2a9d8f", label="≥100% OK"),
            mpatches.Patch(color="#e63946", label="<100% Deficit")
        ])

        # Pie
        ax4 = axes[1,1]
        avgs = [self.df["Solar_MW"].mean(),
                self.df["Wind_MW"].mean(),
                self.df["Hydro_MW"].mean()]
        ax4.pie(avgs, labels=["Solar","Wind","Hydro"],
                colors=[c["Solar"],c["Wind"],c["Hydro"]],
                autopct="%1.1f%%", startangle=140,
                wedgeprops={"edgecolor":"white","linewidth":1.5})
        ax4.set_title("Avg Energy Source Share", fontweight="bold")

        plt.tight_layout()
        plt.savefig(save_path, dpi=150, bbox_inches="tight")
        print(f"📊 Dashboard saved → {save_path}")
        plt.show()  # Colab မှာ inline ပြပေးမယ်


# ─────────────────────────────────────────
# 3. RUN
# ─────────────────────────────────────────

analyzer = EnergyAnalyzer(df)
analyzer.summary()
analyzer.best_month()
analyzer.worst_month()
analyzer.save_csv("energy_report.csv")
analyzer.plot("energy_dashboard.png")

print("\n✅ Done! Check energy_dashboard.png and energy_report.csv")