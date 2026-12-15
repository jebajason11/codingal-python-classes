import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

print("=" * 50)
print(" EXOPLANET CENSUS REPORT")
print("=" * 50)

# STEP 1 - LOAD THE REAL DATA (one row = one confirmed planet)
df = pd.read_csv("exoplanets.csv")
print(f"Loaded {df.shape[0]} planets x {df.shape[1]} columns")
print(df.head())

# STEP 2 - FIND AND CLEAN THE EMPTY CELLS
missing = df.isnull().sum()
print("\nEmpty cells:\n", missing[missing > 0])
sized = df.dropna(subset=["pl_rade"])
print(f"Dropped {len(df) - len(sized)} planets with no radius")

# STEP 3 - WHAT IS A TYPICAL PLANET?
radius = sized["pl_rade"].values
typical = np.median(radius)
print(f"\nRadius: mean {radius.mean():.2f}, median {typical:.2f} Earth radii")

# STEP 4 - IS THE DISCOVERY TREND REAL? (full years only: 2026 is not over)
full_years = df[df["disc_year"] <= 2025]
per_year = full_years.groupby("disc_year").size()
years, counts = per_year.index.values, per_year.values
slope_all, start_all = np.polyfit(years, counts, 1)
peak_year = per_year.idxmax()
keep = years != peak_year
slope_no, start_no = np.polyfit(years[keep], counts[keep], 1)
print(f"\nPeak year {peak_year}: {per_year.max()} planets")
print(f"Trend: {slope_all:+.1f} a year, and {slope_no:+.1f} without {peak_year}")

# STEP 5 - THE DASHBOARD
by_method = df["discoverymethod"].value_counts()
fig, axes = plt.subplots(1, 3, figsize=(18, 5))
axes[0].hist(radius, bins=np.logspace(-0.5, 2, 40), color="steelblue")
axes[0].set_xscale("log")
axes[0].axvline(typical, color="red", linestyle="--", label="Median")
axes[0].axvline(radius.mean(), color="orange", linestyle="--", label="Mean")
axes[0].set_title("How big are exoplanets? (Earth radii)")
axes[0].legend()
axes[1].bar(by_method.head(4).index, by_method.head(4).values, color="seagreen")
axes[1].set_title("How were they found?")
axes[2].plot(years, counts, color="steelblue", label="Discoveries")
axes[2].plot(years, slope_all * years + start_all, "r--", label="Trend (all years)")
axes[2].plot(years, slope_no * years + start_no, "g--", label=f"Trend (no {peak_year})")
axes[2].set_title("Planets found each year")
axes[2].legend()
plt.tight_layout()
plt.savefig("exoplanet_dashboard.png", dpi=150)
plt.show()

# STEP 6 - HEADLINES BACKED BY NUMBERS
top_share = by_method.iloc[0] / len(df) * 100
print("\nHEADLINES")
print(f"1. A typical planet is {typical:.1f} Earth radii wide, not the average {radius.mean():.1f}.")
print(f"2. {top_share:.0f}% of known planets were found by the {by_method.index[0]} method.")
print(f"3. Without {peak_year}, the trend drops from {slope_all:+.1f} to {slope_no:+.1f} planets a year.")
print("Limit: big planets close to their star are the easiest to find, so the census has more of them.")
