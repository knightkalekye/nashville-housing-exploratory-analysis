import os
import matplotlib.pyplot as plt
import pandas as pd
import seaborn as sns
from sqlalchemy import create_engine

# 1. Connect directly to your cleaned MySQL table
engine = create_engine('mysql+mysqlconnector://analyst:Nashville123@localhost/housing_project')
df = pd.read_sql('SELECT * FROM nashville_staging', engine)

# Ensure proper datetime/numeric handling in pandas
df['SaleDate'] = pd.to_datetime(df['SaleDate'])
df['SaleYear'] = df['SaleDate'].dt.year
df['SaleMonth'] = df['SaleDate'].dt.month
df['SaleMonthName'] = df['SaleDate'].dt.strftime('%b')

# Create a folder to save charts cleanly for GitHub
os.makedirs('charts', exist_ok=True)
sns.set_theme(style='whitegrid')

# ==============================================================================
# PART 1: IMPORTANT STATISTICS & ANOMALY DETECTION
# ==============================================================================
print('=== 1. OVERALL SUMMARY STATISTICS ===')
stats_cols = [
    'SalePrice',
    'FinishedArea',
    'Acreage',
    'LandValue',
    'BuildingValue',
    'TotalValue',
    'YearBuilt',
    'Bedrooms',
]
print(df[stats_cols].describe().round(2))

print('\n=== 2. MEDIAN VS MEAN (SKEWNESS CHECK) ===')
print(f"Mean Sale Price:   ${df['SalePrice'].mean():,.2f}")
print(f"Median Sale Price: ${df['SalePrice'].median():,.2f}")

# Detect Outliers using IQR (Interquartile Range)
Q1 = df['SalePrice'].quantile(0.25)
Q3 = df['SalePrice'].quantile(0.75)
IQR = Q3 - Q1
upper_bound = Q3 + 1.5 * IQR
outliers = df[df['SalePrice'] > upper_bound]
low_anomalies = df[df['SalePrice'] < 10000]

print(f'\nHigh-Price Outliers (> ${upper_bound:,.0f}): {len(outliers)} sales')
print(f'Low-Price Anomalies (< $10,000): {len(low_anomalies)} sales')
print('\nTop 5 Highest Sales (Bulk/Commercial Anomalies):')
print(
    df[[
        'ParcelID',
        'LandUse',
        'PropertyCity',
        'SaleDate',
        'SalePrice',
        'FinishedArea',
    ]]
    .sort_values(by='SalePrice', ascending=False)
    .head(5)
)

# ==============================================================================
# PART 2: GENERATE & SAVE 5 CHARTS
# ==============================================================================

# Chart 1: Yearly Average Sale Price & Transaction Volume
yearly = (
    df.groupby('SaleYear')
    .agg(
        avg_price=('SalePrice', 'mean'),
        median_price=('SalePrice', 'median'),
        count=('clean_id', 'count'),
    )
    .reset_index()
)

fig, ax1 = plt.subplots(figsize=(9, 5))
sns.barplot(
    data=yearly,
    x='SaleYear',
    y='count',
    color='#a6cee3',
    alpha=0.7,
    ax=ax1,
    label='Sales Volume',
)
ax1.set_ylabel('Number of Transactions', color='#1f78b4', fontsize=11)
ax2 = ax1.twinx()
sns.lineplot(
    data=yearly,
    x=yearly.index,
    y='median_price',
    color='#e31a1c',
    marker='o',
    linewidth=2.5,
    ax=ax2,
    label='Median Price ($)',
)
ax2.set_ylabel('Median Sale Price ($)', color='#e31a1c', fontsize=11)
plt.title(
    'Nashville Housing: Sales Volume vs. Median Price by Year',
    fontsize=13,
    fontweight='bold',
)
plt.tight_layout()
plt.savefig('charts/1_yearly_trend.png', dpi=300)
plt.close()

# Chart 2: Monthly Seasonality Pattern
month_order = [
    'Jan',
    'Feb',
    'Mar',
    'Apr',
    'May',
    'Jun',
    'Jul',
    'Aug',
    'Sep',
    'Oct',
    'Nov',
    'Dec',
]
monthly = (
    df.groupby('SaleMonthName')['clean_id']
    .count()
    .reindex(month_order)
    .reset_index()
)

plt.figure(figsize=(10, 5))
sns.barplot(
    data=monthly,
    x='SaleMonthName',
    y='clean_id',
    hue='SaleMonthName',
    palette='viridis',
    legend=False,
)
plt.title(
    'Monthly Seasonality: Total Property Sales by Month',
    fontsize=13,
    fontweight='bold',
)
plt.xlabel('Month')
plt.ylabel('Total Transactions')
plt.tight_layout()
plt.savefig('charts/2_monthly_seasonality.png', dpi=300)
plt.close()

# Chart 3: Top Cities by Median Sale Price (Min 50 sales)
city_stats = (
    df.groupby('PropertyCity')
    .agg(median_price=('SalePrice', 'median'), count=('clean_id', 'count'))
    .query('count >= 50')
    .sort_values(by='median_price', ascending=False)
    .reset_index()
)

plt.figure(figsize=(10, 5))
sns.barplot(
    data=city_stats,
    x='median_price',
    y='PropertyCity',
    hue='PropertyCity',
    palette='Blues_r',
    legend=False,
)
plt.title(
    'Median Sale Price by City (Cities with 50+ Sales)',
    fontsize=13,
    fontweight='bold',
)
plt.xlabel('Median Sale Price ($)')
plt.ylabel('City')
plt.tight_layout()
plt.savefig('charts/3_city_prices.png', dpi=300)
plt.close()


# Chart 4: Median Price by Construction Era
def get_era(year):
  if pd.isna(year):
    return 'Unknown'
  elif year < 1950:
    return 'Pre-1950 (Historic)'
  elif year < 1980:
    return '1950-1979 (Mid-Century)'
  elif year < 2000:
    return '1980-1999 (Late 20th C.)'
  else:
    return '2000+ (Modern)'


df['BuildingEra'] = df['YearBuilt'].apply(get_era)
era_order = [
    'Pre-1950 (Historic)',
    '1950-1979 (Mid-Century)',
    '1980-1999 (Late 20th C.)',
    '2000+ (Modern)',
]
era_stats = (
    df[df['BuildingEra'] != 'Unknown']
    .groupby('BuildingEra')['SalePrice']
    .median()
    .reindex(era_order)
    .reset_index()
)

plt.figure(figsize=(9, 5))
sns.barplot(
    data=era_stats,
    x='BuildingEra',
    y='SalePrice',
    hue='BuildingEra',
    palette='magma',
    legend=False,
)
plt.title(
    'Median Sale Price by Construction Era', fontsize=13, fontweight='bold'
)
plt.xlabel('Construction Era')
plt.ylabel('Median Sale Price ($)')
plt.tight_layout()
plt.savefig('charts/4_construction_era.png', dpi=300)
plt.close()

# Chart 5: Finished Area vs. Sale Price (Highlighting Anomalies vs Normal Market)
plt.figure(figsize=(9, 5))
normal_sales = df[(df['SalePrice'] <= 2000000) & (df['FinishedArea'] <= 8000)]
sns.scatterplot(
    data=normal_sales.sample(min(3000, len(normal_sales)), random_state=42),
    x='FinishedArea',
    y='SalePrice',
    alpha=0.4,
    color='#2b8cbe',
)
plt.title(
    'Finished Area (Sq Ft) vs. Sale Price (Core Market Under $2M)',
    fontsize=13,
    fontweight='bold',
)
plt.xlabel('Finished Area (Sq Ft)')
plt.ylabel('Sale Price ($)')
plt.tight_layout()
plt.savefig('charts/5_area_vs_price.png', dpi=300)
plt.close()

print("\nAll 5 charts saved successfully inside the 'charts/' folder!")
