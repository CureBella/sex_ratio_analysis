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
# NOTE: A correlation coefficient only describes statistical association.
# It does NOT imply causation and does NOT mean family size affects sex ratio.
# -------------------------------

# 1. Load CSV file
file_path = "A0101.csv"
df = pd.read_csv(file_path)

print(f"Successfully loaded {len(df)} rows")

# -------------------------------
# 2. Extract required columns
# -------------------------------
df_table = df[["Region", "SexRatio_Total", "Avg_Family_Size"]].copy()
df_table.columns = ["Region", "Total_SexRatio", "Avg_Family_Size"]

# Exclude the national total row
df_table = df_table[df_table["Region"] != "全国"]

print(f"\nTotal provinces: {len(df_table)}")

# -------------------------------
# 3. Calculate correlation coefficient
# -------------------------------
correlation = df_table["Total_SexRatio"].corr(df_table["Avg_Family_Size"])
print(f"\nPearson correlation coefficient: {correlation:.4f}")
print("Note: The coefficient only measures the strength of a linear association; it cannot be used to infer causation.")

# -------------------------------
# 4. Create scatter plot
# -------------------------------
fig, ax = plt.subplots(figsize=(14, 10))

# Scatter points
scatter = ax.scatter(
    df_table["Avg_Family_Size"],
    df_table["Total_SexRatio"],
    s=200,
    c=df_table["Total_SexRatio"],
    cmap="RdYlBu_r",
    edgecolor="black",
    linewidth=1,
    alpha=0.8
)

# Trend line
z = np.polyfit(df_table["Avg_Family_Size"], df_table["Total_SexRatio"], 1)
p = np.poly1d(z)
x_trend = np.linspace(df_table["Avg_Family_Size"].min() - 0.1,
                      df_table["Avg_Family_Size"].max() + 0.1, 100)
ax.plot(x_trend, p(x_trend), color="red", linewidth=2, label=f"Trend Line (r={correlation:.3f})")

# Annotate each point with province name
for idx, row in df_table.iterrows():
    ax.annotate(
        row["Region"],
        xy=(row["Avg_Family_Size"], row["Total_SexRatio"]),
        xytext=(5, 5),
        textcoords="offset points",
        fontsize=9,
        fontweight="bold",
        alpha=0.8
    )

# Baseline at y=100
ax.axhline(y=100, color="gray", linestyle="--", linewidth=1.5, alpha=0.7, label="Baseline (100)")

# Chart title and labels
ax.set_title("Sex Ratio vs Average Family Size by Region, China (2020)",
             fontsize=18, pad=20, fontweight="bold")
ax.set_xlabel("Average Family Size (Persons/Household)", fontsize=14)
ax.set_ylabel("Total Sex Ratio (Male / Female x 100)", fontsize=14)

# Axis ranges
ax.set_xlim(2.0, 3.3)
ax.set_ylim(97, 115)

# Grid
ax.grid(True, linestyle=":", alpha=0.6)

# Legend
ax.legend(loc='upper right', fontsize=12)

# Color bar
cbar = fig.colorbar(scatter, ax=ax, shrink=0.6)
cbar.set_label("Sex Ratio (Female = 100)", fontsize=12)

plt.tight_layout()
plt.savefig("04_sex_ratio_vs_family_size.png", dpi=300, bbox_inches="tight", facecolor="white")
plt.show()

print("\nScatter plot saved as '04_sex_ratio_vs_family_size.png'")

# -------------------------------
# 5. Output detailed data
# -------------------------------
print("\nDetailed data (sorted by Sex Ratio):")
df_sorted = df_table.sort_values(by="Total_SexRatio", ascending=False)
print(df_sorted[["Region", "Total_SexRatio", "Avg_Family_Size"]].to_string(index=False))
