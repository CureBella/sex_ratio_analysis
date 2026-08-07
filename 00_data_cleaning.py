# -*- coding: utf-8 -*-
"""Clean A0101.xls: households, population and sex ratios by region -> CSV.

Data source: National Bureau of Statistics of China, 7th National Population Census (2020)
Download: https://www.stats.gov.cn/sj/pcsj
Reference year: 2020 (census reference date: 00:00, 1 November 2020)
"""
import pandas as pd

SRC = "A0101.xls"
OUT = "A0101.csv"

df = pd.read_excel(SRC, header=None)

header_row = 6
data = df.iloc[header_row + 1:].copy()

col_names = [
    "Region",
    "Households_Total", "Households_Family", "Households_Collective",
    "Population_Total", "Population_Male", "Population_Female", "SexRatio_Total",
    "Family_Subtotal", "Family_Male", "Family_Female", "SexRatio_Family",
    "Collective_Subtotal", "Collective_Male", "Collective_Female", "SexRatio_Collective",
    "Avg_Family_Size",
]
data.columns = col_names

data = data[data["Region"].notna()].copy()
data["Region"] = data["Region"].astype(str).str.replace(r"\s+", "", regex=True)
data = data[data["Region"] != ""]

for c in col_names[1:]:
    data[c] = pd.to_numeric(data[c], errors="coerce")

data = data.reset_index(drop=True)

data.to_csv(OUT, index=False, encoding="utf-8-sig")

print(f"Cleaned {len(data)} records -> {OUT}")
print(data.head(3).to_string(index=False))
