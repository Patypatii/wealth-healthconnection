import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
import os
import re

# Paths
base_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
raw_dir = os.path.join(base_dir, 'data', 'raw')
cleaned_dir = os.path.join(base_dir, 'data', 'cleaned')
graph_dir = os.path.join(base_dir, 'final_report', 'graphs')
os.makedirs(cleaned_dir, exist_ok=True)
os.makedirs(graph_dir, exist_ok=True)

# 1. Cleaning
def clean_country_name(name):
    return re.sub(r'\s*\(.*?\)', '', name).strip()

def is_aggregate(name):
    aggregates = ['World', 'income', 'Europe & Central Asia', 'East Asia & Pacific', 'total', 'dividend', 'Arab World']
    return any(agg.lower() in name.lower() for agg in aggregates)

files = {'gdp': 'gdp_per_capita.csv', 'le': 'life_expectancy.csv'}
dfs = {}
for key, filename in files.items():
    df = pd.read_csv(os.path.join(raw_dir, filename))
    df['country_name_clean'] = df['country_name'].apply(clean_country_name)
    df = df[~df['country_name'].apply(is_aggregate)]
    dfs[key] = df

# 2. Analysis & Graphs
YEAR = 2022
gdp_22 = dfs['gdp'][dfs['gdp']['year'] == YEAR][['country_name_clean', 'value']].rename(columns={'value': 'gdp'})
le_22 = dfs['le'][dfs['le']['year'] == YEAR][['country_name_clean', 'value']].rename(columns={'value': 'le'})
merged = pd.merge(gdp_22, le_22, on='country_name_clean').dropna()

# Histogram
fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(15, 6))
ax1.hist(merged['gdp'], bins=30, color='skyblue', edgecolor='black')
ax1.set_title('GDP Distribution')
ax2.hist(merged['le'], bins=20, color='salmon', edgecolor='black')
ax2.set_title('Life Expectancy Distribution')
plt.savefig(os.path.join(graph_dir, 'distributions.png'))

# Scatter
plt.figure(figsize=(10, 6))
plt.scatter(merged['gdp'], merged['le'], alpha=0.6, color='green')
plt.title('Wealth vs Longevity')
plt.savefig(os.path.join(graph_dir, 'scatter_gdp_le.png'))

# Violin Plot with Jitter (Premium Format)
merged['income_bracket'] = pd.qcut(merged['gdp'], q=4, labels=['Low', 'Low-Mid', 'Up-Mid', 'High'])
plt.figure(figsize=(12, 7))
sns.set_style("whitegrid")
sns.violinplot(x='income_bracket', y='le', data=merged, inner=None, palette='muted', alpha=0.3)
sns.stripplot(x='income_bracket', y='le', data=merged, color='black', alpha=0.5, jitter=True)
plt.title('Distribution of Life Expectancy by Income Bracket (2022)', fontsize=15, pad=20)
plt.xlabel('Income Bracket', fontsize=12)
plt.ylabel('Life Expectancy (Years)', fontsize=12)
sns.despine(left=True, bottom=True)
plt.savefig(os.path.join(graph_dir, 'boxplot_income_le_premium.png'), dpi=300, bbox_inches='tight')

# Save Cleaned Data
for key, df in dfs.items():
    df.to_csv(os.path.join(cleaned_dir, f"{key}_cleaned.csv"), index=False)

# Save Summary Table to final_report
summary = merged.groupby('income_bracket', observed=True)['le'].agg(['mean', 'median', 'std', 'count']).reset_index()
summary.to_csv(os.path.join(base_dir, 'final_report', 'income_bracket_summary.csv'), index=False)

print(f"Generated assets in {graph_dir} and report files in final_report/")
