import pandas as pd
import geopandas as gpd
import matplotlib.pyplot as plt
import matplotlib

matplotlib.rcParams['font.sans-serif'] = ['SimHei', 'Microsoft YaHei', 'Arial Unicode MS']
matplotlib.rcParams['axes.unicode_minus'] = False

# -------------------------------
# Data source: National Bureau of Statistics of China, 7th National Population Census (2020)
# Download: https://www.stats.gov.cn/sj/pcsj
# Reference year: 2020 (census reference date: 00:00, 1 November 2020)
# This map only describes the spatial distribution of sex ratios across
# provinces; it does not infer causes.
# -------------------------------

# 1. Load CSV file
file_path = "A0101.csv"
df = pd.read_csv(file_path)

print(f"Successfully loaded {len(df)} rows")

# -------------------------------
# 2. Extract required columns
# -------------------------------
df_table = df[["Region", "SexRatio_Total"]].copy()
df_table.columns = ["Region", "Total_SexRatio"]

# Exclude the national total row
df_table = df_table[df_table["Region"] != "全国"]

print(f"\nTotal provinces: {len(df_table)}")

# -------------------------------
# 3. Map Chinese region names to GeoJSON full names
# -------------------------------
region_mapping = {
    "北京": "北京市",
    "天津": "天津市",
    "河北": "河北省",
    "山西": "山西省",
    "内蒙古": "内蒙古自治区",
    "辽宁": "辽宁省",
    "吉林": "吉林省",
    "黑龙江": "黑龙江省",
    "上海": "上海市",
    "江苏": "江苏省",
    "浙江": "浙江省",
    "安徽": "安徽省",
    "福建": "福建省",
    "江西": "江西省",
    "山东": "山东省",
    "河南": "河南省",
    "湖北": "湖北省",
    "湖南": "湖南省",
    "广东": "广东省",
    "广西": "广西壮族自治区",
    "海南": "海南省",
    "重庆": "重庆市",
    "四川": "四川省",
    "贵州": "贵州省",
    "云南": "云南省",
    "西藏": "西藏自治区",
    "陕西": "陕西省",
    "甘肃": "甘肃省",
    "青海": "青海省",
    "宁夏": "宁夏回族自治区",
    "新疆": "新疆维吾尔自治区",
}

df_table["MapRegion"] = df_table["Region"].map(region_mapping)

# -------------------------------
# 4. Load China GeoJSON data
# -------------------------------
print("\nLoading China map data...")
url = "https://geo.datav.aliyun.com/areas_v3/bound/100000_full.json"
china_gdf = gpd.read_file(url)
print("Map data loaded!")

# Find the name column
name_col = None
for col in china_gdf.columns:
    if col.lower() in ["name", "areaname", "region", "NAME"]:
        name_col = col
        break

if name_col is None:
    name_col = china_gdf.columns[0]

print(f"Using column: '{name_col}'")

# -------------------------------
# 5. Merge data
# -------------------------------
china_gdf = china_gdf.merge(
    df_table[["MapRegion", "Total_SexRatio"]],
    left_on=name_col,
    right_on="MapRegion",
    how="left"
)

# Check data coverage
has_data = china_gdf["Total_SexRatio"].notna().sum()
total = len(china_gdf)
print(f"\nProvinces with data on map: {has_data}/{total}")

# Check missing provinces
no_data = china_gdf[china_gdf["Total_SexRatio"].isna()]
if len(no_data) > 0:
    no_data_names = no_data[name_col].tolist()
    mainland_missing = [n for n in no_data_names if n not in ["台湾省", "香港特别行政区", "澳门特别行政区", ""]]
    if mainland_missing:
        print(f"\nMissing mainland provinces: {mainland_missing}")
    else:
        print("\nAll mainland provinces have data!")

# -------------------------------
# 6. Create map
# -------------------------------
fig, ax = plt.subplots(figsize=(16, 14))

# Plot choropleth map
china_gdf.plot(
    column="Total_SexRatio",
    ax=ax,
    cmap="RdYlBu_r",
    legend=True,
    legend_kwds={
        "label": "Sex Ratio (Female = 100)",
        "shrink": 0.6,
        "pad": 0.02,
        "orientation": "horizontal",
        "aspect": 30,
        "fraction": 0.05
    },
    edgecolor="black",
    linewidth=0.5,
    missing_kwds={"color": "#e8e8e8", "label": "No Data"}
)

# Add sex ratio labels on each province
for idx, row in china_gdf.iterrows():
    if pd.notna(row["Total_SexRatio"]):
        if row.geometry is not None:
            try:
                centroid = row.geometry.centroid
                ax.annotate(
                    f"{row['Total_SexRatio']:.1f}",
                    xy=(centroid.x, centroid.y),
                    fontsize=9,
                    ha="center",
                    va="center",
                    fontweight="bold",
                    color="black",
                    bbox=dict(
                        boxstyle="round,pad=0.3",
                        facecolor="white",
                        alpha=0.7,
                        edgecolor="none"
                    )
                )
            except:
                pass

# Chart title and labels
ax.set_title("Spatial Distribution of Sex Ratio by Region, China (2020)",
             fontsize=20, pad=25, fontweight="bold")
ax.set_axis_off()

# Add data source note
ax.text(
    0.02, 0.02,
    "Data source: National Bureau of Statistics of China,\n"
    "7th National Population Census (2020), https://www.stats.gov.cn/sj/pcsj\n"
    "Note: Red indicates a higher sex ratio (relatively more males);\n"
    "blue indicates a lower sex ratio (relatively more females)",
    transform=ax.transAxes,
    fontsize=11,
    va="bottom",
    bbox=dict(boxstyle="round,pad=0.5", facecolor="white", alpha=0.8)
)

# Save
plt.tight_layout()
plt.savefig("03_sex_ratio_map.png", dpi=300, bbox_inches="tight", facecolor="white")
plt.show()

print("\nMap saved as '03_sex_ratio_map.png'")
