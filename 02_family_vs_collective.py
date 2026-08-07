import pandas as pd
import matplotlib.pyplot as plt
import numpy as np
import matplotlib

matplotlib.rcParams['font.sans-serif'] = ['SimHei', 'Microsoft YaHei', 'Arial Unicode MS']
matplotlib.rcParams['axes.unicode_minus'] = False

# -------------------------------
# Data source: National Bureau of Statistics of China, 7th National Population Census (2020)
# Download: https://www.stats.gov.cn/sj/pcsj
# Reference year: 2020 (census reference date: 00:00, 1 November 2020)
# This chart only describes the difference between family and collective
# households; it does not infer causes.
# -------------------------------

# 1. Read CSV file
file_path = "A0101.csv"
df = pd.read_csv(file_path)

print(f"Loaded {len(df)} rows")

# -------------------------------
# 2. Extract required columns
# -------------------------------
df_table = df[["Region", "SexRatio_Family", "SexRatio_Collective"]].copy()
df_table.columns = ["Region", "Family_SexRatio", "Collective_SexRatio"]

# Exclude the national total row
df_table = df_table[df_table["Region"] != "全国"]

print(f"\n{len(df_table)} provinces")

# Sort by family household sex ratio (descending)
df_sorted = df_table.sort_values(by="Family_SexRatio", ascending=False).reset_index(drop=True)

print("\nAll province data:")
print(df_sorted.to_string(index=False))

# -------------------------------
# 3. Create grouped bar chart
# -------------------------------
regions = df_sorted["Region"]
x = np.arange(len(regions))  # X position of each province
width = 0.35  # bar width

fig, ax = plt.subplots(figsize=(18, 10))

# Draw two groups of bars
bars1 = ax.bar(x - width/2, df_sorted["Family_SexRatio"], width,
               label="Family Households", color="skyblue", edgecolor="navy", linewidth=1.2)
bars2 = ax.bar(x + width/2, df_sorted["Collective_SexRatio"], width,
               label="Collective Households", color="salmon", edgecolor="darkred", linewidth=1.2)

# Baseline 100
ax.axhline(y=100, color="red", linestyle="--", linewidth=1.5, label="Baseline (100)")

# Title and labels
ax.set_title("Sex Ratio: Family vs Collective Households, China (2020, Female = 100)",
             fontsize=18, pad=20, fontweight="bold")
ax.set_xlabel("Region", fontsize=14)
ax.set_ylabel("Sex Ratio (Male / Female x 100)", fontsize=14)
ax.set_xticks(x)
ax.set_xticklabels(regions, rotation=45, ha="right", fontsize=10)
ax.legend(loc='upper right', fontsize=12)
ax.grid(axis="y", linestyle=":", alpha=0.6)

# Value labels on top of bars
for bar in bars1:
    height = bar.get_height()
    ax.text(bar.get_x() + bar.get_width()/2., height + 0.5,
            f'{height:.1f}', ha='center', va='bottom', fontsize=7, fontweight='bold')

for bar in bars2:
    height = bar.get_height()
    ax.text(bar.get_x() + bar.get_width()/2., height + 0.5,
            f'{height:.1f}', ha='center', va='bottom', fontsize=7, fontweight='bold')

plt.tight_layout()
plt.savefig("02_family_vs_collective.png", dpi=300, bbox_inches="tight")
plt.show()

print("\nGrouped bar chart saved as '02_family_vs_collective.png'")
