import pandas as pd
import matplotlib.pyplot as plt
import matplotlib

matplotlib.rcParams['font.sans-serif'] = ['SimHei', 'Microsoft YaHei', 'Arial Unicode MS']
matplotlib.rcParams['axes.unicode_minus'] = False

# -------------------------------
# Data source: National Bureau of Statistics of China, 7th National Population Census (2020)
# Download: https://www.stats.gov.cn/sj/pcsj
# Reference year: 2020 (census reference date: 00:00, 1 November 2020)
# This chart only describes the distribution of sex ratios across provinces;
# it does not infer causes.
# -------------------------------

# 1. Read CSV file
file_path = "A0101.csv"
df = pd.read_csv(file_path)

print(f"Loaded {len(df)} rows")
print("\nColumns:")
print(df.columns.tolist())

# -------------------------------
# 2. Extract Region and Total Sex Ratio
# -------------------------------
df_table = df[["Region", "SexRatio_Total"]].copy()
df_table.columns = ["Region", "Total_SexRatio"]

# Exclude the national total row
df_table = df_table[df_table["Region"] != "全国"]

print(f"\n{len(df_table)} provinces")

# Sort by sex ratio (descending)
df_sorted = df_table.sort_values(by="Total_SexRatio", ascending=False).reset_index(drop=True)

print("\nAll provinces and sex ratios (sorted):")
print(df_sorted.to_string(index=False))

# -------------------------------
# 3. Create bar chart
# -------------------------------
plt.figure(figsize=(18, 10))
bars = plt.bar(df_sorted["Region"], df_sorted["Total_SexRatio"],
               color="skyblue", edgecolor="navy", linewidth=1.2)

# Baseline 100
plt.axhline(y=100, color="red", linestyle="--", linewidth=1.5, label="Baseline (100)")

# Title and labels
plt.title("Provincial Sex Ratio Ranking, China (2020, Female = 100)", fontsize=18, pad=20, fontweight="bold")
plt.xlabel("Region", fontsize=14)
plt.ylabel("Sex Ratio (Male / Female x 100)", fontsize=14)
plt.xticks(rotation=45, ha="right", fontsize=10)
plt.legend(loc='upper right', fontsize=12)
plt.grid(axis="y", linestyle=":", alpha=0.6)

# Value labels on top of bars
for bar in bars:
    height = bar.get_height()
    plt.text(
        bar.get_x() + bar.get_width() / 2.,
        height + 0.3,
        f'{height:.1f}',
        ha='center',
        va='bottom',
        fontsize=8,
        fontweight='bold'
    )

plt.tight_layout()
plt.savefig("01_sex_ratio_ranking.png", dpi=300, bbox_inches="tight")
plt.show()

print("\nChart saved as '01_sex_ratio_ranking.png'")
