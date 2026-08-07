# 2020年中国分地区人口性别比分析 / Analysis of Regional Sex Ratios in China (2020)

---

# 中文版

## 一、研究背景

人口性别比（女性人口=100时男性人口的数量）是衡量人口结构均衡程度的重要指标，直接关系到婚姻市场匹配、劳动力供给和社会长期稳定。第七次全国人口普查（2020年）为观察中国人口结构提供了最权威、最完整的截面数据。其中，各省份在家庭户、集体户人口性别比以及平均家庭户规模上表现出明显差异，这些差异可能反映人口流动、经济发展、生育偏好等多种因素的共同作用。本报告基于普查公开数据，以描述性统计和可视化的方式刻画各省人口性别比的基本格局，为后续深入研究提供基础，而非对成因做出因果性判断。

## 二、数据来源与年份

- **数据来源**：国家统计局《中国人口普查年鉴2020》表1-1《全国分地区户数、人口数和性别比》
- **下载地址**：https://www.stats.gov.cn/sj/pcsj
- **普查年份**：2020年（第七次全国人口普查，普查标准时点为2020年11月1日零时）
- **覆盖范围**：全国及31个省、自治区、直辖市（不含港澳台）
- **主要字段**：
  - 户数：合计、家庭户、集体户
  - 人口数：合计、男、女，性别比（女=100）
  - 家庭户性别比、集体户性别比（女=100）
  - 平均家庭户规模（人/户）
- **原始数据文件**：`A0101.xls`（由 `00_data_cleaning.py` 清洗为 `A0101.csv`）

## 三、研究问题

1. 2020年各省总人口性别比呈现怎样的分布？哪些省份明显偏高或偏低？
2. 家庭户与集体户的性别比是否存在系统性差异？
3. 各省人口性别比在空间上呈现怎样的格局？
4. 人口性别比与平均家庭户规模之间是否存在统计关联？

## 四、文件结构与使用方法

| 文件 | 内容 |
| --- | --- |
| `A0101.xls` / `A0101.csv` | 原始数据 / 清洗后数据 |
| `00_data_cleaning.py` | 将 xls 清洗为标准 CSV |
| `01_sex_ratio_ranking.py` | 各省总人口性别比排名柱状图 |
| `02_family_vs_collective.py` | 家庭户与集体户性别比分组柱状图 |
| `03_sex_ratio_map.py` | 各省性别比地理分布图（需联网加载地图） |
| `04_sex_ratio_vs_family_size.py` | 性别比与平均家庭户规模散点图及相关系数 |

运行顺序：先运行 `00_data_cleaning.py` 生成 CSV，再运行其余脚本生成图表。

## 五、主要发现与结论

> 说明：以下结论均为**描述性**结论，仅反映2020年普查时点的数据特征，不推断成因，也不应外推到其他年份。

1. **总人口性别比**：全国总人口性别比为104.8（女=100）。各省介于约99.7至113.1之间，其中广东（113.1）、海南（112.9）最高，吉林（99.7）、辽宁（99.7）最低。多数省份性别比高于100，即男性人口多于女性。
2. **家庭户与集体户差异**：几乎所有省份集体户性别比都明显高于家庭户性别比（如新疆、上海、北京等），提示集体户中男性人口占比显著偏高。这一现象与人口流动（如外来务工人员以男性为主）的既有研究结论方向一致，但本报告数据本身不能证明其成因。
3. **空间格局**：南方与东部沿海省份性别比总体偏高，东北地区相对偏低。需要强调的是，该格局与人口流入流出方向大致吻合，但仅凭本数据集无法确证因果关系。
4. **性别比与家庭规模**：各省人口性别比与平均家庭户规模之间存在中等程度的正相关（Pearson r ≈ 0.45）。该相关仅表示统计关联，不能解读为"家庭规模越大导致性别比越高"，两者可能同时受人口流动、城乡结构、生育偏好等因素影响。

## 六、局限与注意事项

- 本分析为**描述性分析**，样本为31个省级单元，样本量小，统计推断意义有限。
- 相关系数受样本量、离群值影响，且不代表因果关系。
- 空间地图中香港、澳门、台湾暂无对应普查数据。
- 如需检验成因（如迁移、生育偏好对性别比的影响），需要引入人口迁移、出生人口性别比等更多维度的数据，并使用适当的因果推断方法。

## 七、AI 使用说明

| 项目 | 内容 |
| --- | --- |
| 使用的AI工具 | DeepSeek |
| 主要用途 | 代码生成、调试辅助、文档撰写、思路整理 |

---

# English Version

## 1. Research Background

The sex ratio (the number of males per 100 females) is a key indicator of the balance of a population structure. It is closely related to marriage market matching, labor supply, and long-term social stability. The 7th National Population Census (2020) provides the most authoritative and complete cross-sectional data on China's population structure. Provinces differ markedly in the sex ratios of family and collective households as well as in average family size. These differences may reflect the combined effects of population migration, economic development, fertility preferences, and other factors. Based on published census data, this report uses descriptive statistics and visualization to depict the basic pattern of provincial sex ratios, providing a foundation for further research rather than causal conclusions.

## 2. Data Source and Year

- **Data source**: Table 1-1 "Households, Population and Sex Ratio by Region" from the *China Population Census Yearbook 2020*, National Bureau of Statistics of China
- **Download**: https://www.stats.gov.cn/sj/pcsj
- **Census year**: 2020 (7th National Population Census, reference date: 00:00, 1 November 2020)
- **Coverage**: National and 31 provincial-level regions (excluding Hong Kong, Macao and Taiwan)
- **Main fields**:
  - Households: Total, Family, Collective
  - Population: Total, Male, Female, Sex Ratio (Female = 100)
  - Family and Collective Household Sex Ratios (Female = 100)
  - Average Family Household Size (Persons/Household)
- **Raw data file**: `A0101.xls` (cleaned into `A0101.csv` by `00_data_cleaning.py`)

## 3. Research Questions

1. What is the distribution of provincial total sex ratios in 2020? Which provinces are notably high or low?
2. Is there a systematic difference in sex ratio between family and collective households?
3. What is the spatial pattern of provincial sex ratios?
4. Is there a statistical association between sex ratio and average family size?

## 4. File Structure and Usage

| File | Content |
| --- | --- |
| `A0101.xls` / `A0101.csv` | Raw data / Cleaned data |
| `00_data_cleaning.py` | Clean xls into standard CSV |
| `01_sex_ratio_ranking.py` | Bar chart of provincial sex ratio ranking |
| `02_family_vs_collective.py` | Grouped bar chart of family vs collective households |
| `03_sex_ratio_map.py` | Choropleth map of provincial sex ratios (requires internet) |
| `04_sex_ratio_vs_family_size.py` | Scatter plot and correlation of sex ratio vs average family size |

Run order: first run `00_data_cleaning.py` to generate the CSV, then run the other scripts to produce the figures.

## 5. Main Findings and Conclusions

> Note: All conclusions below are **descriptive**. They only reflect the data characteristics at the 2020 census reference date, do not infer causes, and should not be extrapolated to other years.

1. **Total sex ratio**: The national total sex ratio was 104.8 (Female = 100). Provincial values ranged from about 99.7 to 113.1; Guangdong (113.1) and Hainan (112.9) were the highest, while Jilin (99.7) and Liaoning (99.7) were the lowest. Most provinces exceeded 100, meaning more males than females.
2. **Family vs collective households**: The collective household sex ratio was noticeably higher than the family household sex ratio in almost all provinces (e.g. Xinjiang, Shanghai, Beijing), suggesting males are over-represented in collective households. This pattern is consistent with existing research on population migration (e.g. predominantly male migrant workers), but the present data alone cannot prove its causes.
3. **Spatial pattern**: Sex ratios were generally higher in southern and eastern coastal provinces and relatively lower in the northeast. It should be emphasized that this pattern roughly coincides with population inflow/outflow directions, but causation cannot be confirmed with this dataset alone.
4. **Sex ratio and family size**: There is a moderate positive correlation between provincial sex ratio and average family size (Pearson r ≈ 0.45). This correlation only indicates a statistical association; it cannot be interpreted as "larger family size causes a higher sex ratio". Both variables may be simultaneously affected by population migration, urban-rural structure, fertility preferences, and other factors.

## 6. Limitations and Cautions

- This is a **descriptive** analysis with only 31 provincial units; the small sample size limits the value of statistical inference.
- The correlation coefficient is affected by sample size and outliers and does not imply causation.
- No census data is available for Hong Kong, Macao and Taiwan in the map.
- To test causes (e.g. the effects of migration or fertility preferences on the sex ratio), additional dimensions of data such as migration and sex ratio at birth are needed, together with appropriate causal inference methods.

## 7. AI Tools Declaration

| Item | Content |
| --- | --- |
| AI Tool Used | DeepSeek |
| Main Purpose | Code generation, debugging assistance, documentation writing, and idea organization |


