"""
Data Science Task: Analysis of Fear & Greed Index vs Trading Performance
This script performs comprehensive analysis on the provided datasets.
"""

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
from datetime import datetime
import warnings
warnings.filterwarnings('ignore')

# Set style for better visualizations
sns.set_style("whitegrid")
plt.rcParams['figure.figsize'] = (12, 6)

print("=" * 80)
print("DATA SCIENCE TASK: FEAR & GREED INDEX vs TRADING PERFORMANCE ANALYSIS")
print("=" * 80)

# ============================================================================
# 1. DATA LOADING
# ============================================================================
print("\n1. LOADING DATA...")
print("-" * 80)

try:
    # Load Fear & Greed Index data
    fear_greed_df = pd.read_csv('fear_greed_index.csv')
    print(f"✓ Fear & Greed Index data loaded: {len(fear_greed_df)} rows")
    
    # Load Historical Trading data
    historical_df = pd.read_csv('historical_data.csv')
    print(f"✓ Historical Trading data loaded: {len(historical_df)} rows")
    
except Exception as e:
    print(f"✗ Error loading data: {e}")
    exit(1)

# ============================================================================
# 2. DATA EXPLORATION & CLEANING
# ============================================================================
print("\n2. DATA EXPLORATION & CLEANING...")
print("-" * 80)

# Fear & Greed Index Data
print("\nFear & Greed Index Data Info:")
print(f"  - Shape: {fear_greed_df.shape}")
print(f"  - Columns: {list(fear_greed_df.columns)}")
print(f"  - Missing values: {fear_greed_df.isnull().sum().sum()}")
print(f"  - Date range: {fear_greed_df['date'].min()} to {fear_greed_df['date'].max()}")
print(f"  - Value range: {fear_greed_df['value'].min()} to {fear_greed_df['value'].max()}")
print(f"  - Classifications: {fear_greed_df['classification'].value_counts().to_dict()}")

# Convert date to datetime
fear_greed_df['date'] = pd.to_datetime(fear_greed_df['date'])

# Historical Trading Data
print("\nHistorical Trading Data Info:")
print(f"  - Shape: {historical_df.shape}")
print(f"  - Columns: {list(historical_df.columns)}")
print(f"  - Missing values: {historical_df.isnull().sum().sum()}")
print(f"  - Unique coins: {historical_df['Coin'].nunique()}")
print(f"  - Coins: {historical_df['Coin'].unique()[:10]}")  # Show first 10
print(f"  - Trade sides: {historical_df['Side'].value_counts().to_dict()}")

# Convert timestamp columns
if 'Timestamp IST' in historical_df.columns:
    # Handle date format: "02-12-2024 22:50" (DD-MM-YYYY HH:MM)
    historical_df['Timestamp IST'] = pd.to_datetime(historical_df['Timestamp IST'], format='%d-%m-%Y %H:%M', errors='coerce')
    # Extract date only for merging
    historical_df['trade_date'] = historical_df['Timestamp IST'].dt.date
    historical_df['trade_date'] = pd.to_datetime(historical_df['trade_date'])
elif 'Timestamp' in historical_df.columns:
    # Fallback: try to parse timestamp column if it exists
    historical_df['Timestamp'] = pd.to_datetime(historical_df['Timestamp'], errors='coerce', unit='s')
    historical_df['trade_date'] = historical_df['Timestamp'].dt.date
    historical_df['trade_date'] = pd.to_datetime(historical_df['trade_date'])

# ============================================================================
# 3. DATA PREPROCESSING
# ============================================================================
print("\n3. DATA PREPROCESSING...")
print("-" * 80)

# Calculate daily trading metrics
daily_trades = historical_df.groupby('trade_date').agg({
    'Closed PnL': ['sum', 'mean', 'count'],
    'Size USD': 'sum',
    'Fee': 'sum',
    'Side': lambda x: (x == 'BUY').sum()  # Count of BUY trades
}).reset_index()

daily_trades.columns = ['date', 'total_pnl', 'avg_pnl', 'trade_count', 'total_volume', 'total_fees', 'buy_count']
daily_trades['sell_count'] = daily_trades['trade_count'] - daily_trades['buy_count']
daily_trades['buy_sell_ratio'] = daily_trades['buy_count'] / (daily_trades['sell_count'] + 1)  # +1 to avoid division by zero

print(f"✓ Calculated daily trading metrics: {len(daily_trades)} days")

# Merge datasets
merged_df = pd.merge(
    fear_greed_df,
    daily_trades,
    on='date',
    how='inner'
)

print(f"✓ Merged datasets: {len(merged_df)} days with both fear/greed and trading data")

# ============================================================================
# 4. EXPLORATORY DATA ANALYSIS
# ============================================================================
print("\n4. EXPLORATORY DATA ANALYSIS...")
print("-" * 80)

# Summary statistics
print("\nSummary Statistics:")
print(merged_df[['value', 'total_pnl', 'avg_pnl', 'trade_count', 'total_volume']].describe())

# Correlation analysis
print("\nCorrelation Matrix:")
correlation_cols = ['value', 'total_pnl', 'avg_pnl', 'trade_count', 'total_volume', 'buy_sell_ratio']
corr_matrix = merged_df[correlation_cols].corr()
print(corr_matrix)

# ============================================================================
# 5. STATISTICAL ANALYSIS
# ============================================================================
print("\n5. STATISTICAL ANALYSIS...")
print("-" * 80)

# Performance by Fear/Greed classification
print("\nTrading Performance by Fear/Greed Classification:")
performance_by_class = merged_df.groupby('classification').agg({
    'total_pnl': ['mean', 'sum', 'std'],
    'avg_pnl': 'mean',
    'trade_count': 'mean',
    'total_volume': 'mean'
}).round(2)
print(performance_by_class)

# Statistical tests
from scipy import stats

# Compare performance in Fear vs Greed periods
fear_periods = merged_df[merged_df['classification'].isin(['Fear', 'Extreme Fear'])]
greed_periods = merged_df[merged_df['classification'].isin(['Greed', 'Extreme Greed'])]

if len(fear_periods) > 0 and len(greed_periods) > 0:
    t_stat, p_value = stats.ttest_ind(fear_periods['total_pnl'], greed_periods['total_pnl'])
    print(f"\nT-test: Fear vs Greed periods (Total PnL)")
    print(f"  - T-statistic: {t_stat:.4f}")
    print(f"  - P-value: {p_value:.4f}")
    print(f"  - Mean PnL (Fear): {fear_periods['total_pnl'].mean():.2f}")
    print(f"  - Mean PnL (Greed): {greed_periods['total_pnl'].mean():.2f}")

# ============================================================================
# 6. VISUALIZATIONS
# ============================================================================
print("\n6. CREATING VISUALIZATIONS...")
print("-" * 80)

# Create output directory for plots
import os
os.makedirs('plots', exist_ok=True)

# 1. Fear & Greed Index Over Time
plt.figure(figsize=(14, 6))
plt.plot(merged_df['date'], merged_df['value'], linewidth=1.5, alpha=0.7)
plt.axhline(y=50, color='gray', linestyle='--', label='Neutral (50)')
plt.fill_between(merged_df['date'], 0, 25, alpha=0.2, color='red', label='Extreme Fear')
plt.fill_between(merged_df['date'], 25, 45, alpha=0.2, color='orange', label='Fear')
plt.fill_between(merged_df['date'], 45, 55, alpha=0.2, color='yellow', label='Neutral')
plt.fill_between(merged_df['date'], 55, 75, alpha=0.2, color='lightgreen', label='Greed')
plt.fill_between(merged_df['date'], 75, 100, alpha=0.2, color='green', label='Extreme Greed')
plt.xlabel('Date')
plt.ylabel('Fear & Greed Index Value')
plt.title('Fear & Greed Index Over Time')
plt.legend(loc='best')
plt.xticks(rotation=45)
plt.tight_layout()
plt.savefig('plots/fear_greed_index_timeline.png', dpi=300, bbox_inches='tight')
print("✓ Saved: plots/fear_greed_index_timeline.png")
plt.close()

# 2. Trading PnL Over Time
plt.figure(figsize=(14, 6))
plt.plot(merged_df['date'], merged_df['total_pnl'], linewidth=1.5, color='blue', alpha=0.7)
plt.axhline(y=0, color='red', linestyle='--', linewidth=1)
plt.xlabel('Date')
plt.ylabel('Total Daily PnL (USD)')
plt.title('Daily Trading PnL Over Time')
plt.xticks(rotation=45)
plt.tight_layout()
plt.savefig('plots/daily_pnl_timeline.png', dpi=300, bbox_inches='tight')
print("✓ Saved: plots/daily_pnl_timeline.png")
plt.close()

# 3. Correlation Heatmap
plt.figure(figsize=(10, 8))
sns.heatmap(corr_matrix, annot=True, fmt='.2f', cmap='coolwarm', center=0,
            square=True, linewidths=1, cbar_kws={"shrink": 0.8})
plt.title('Correlation Matrix: Fear/Greed Index vs Trading Metrics')
plt.tight_layout()
plt.savefig('plots/correlation_heatmap.png', dpi=300, bbox_inches='tight')
print("✓ Saved: plots/correlation_heatmap.png")
plt.close()

# 4. Performance by Classification
fig, axes = plt.subplots(2, 2, figsize=(14, 10))

# Average PnL by classification
class_order = ['Extreme Fear', 'Fear', 'Neutral', 'Greed', 'Extreme Greed']
performance_by_class_ordered = merged_df.groupby('classification')['total_pnl'].mean().reindex(class_order, fill_value=0)
axes[0, 0].bar(performance_by_class_ordered.index, performance_by_class_ordered.values, color=['red', 'orange', 'yellow', 'lightgreen', 'green'])
axes[0, 0].set_title('Average Daily PnL by Fear/Greed Classification')
axes[0, 0].set_ylabel('Average PnL (USD)')
axes[0, 0].tick_params(axis='x', rotation=45)

# Trade count by classification
trade_count_by_class = merged_df.groupby('classification')['trade_count'].mean().reindex(class_order, fill_value=0)
axes[0, 1].bar(trade_count_by_class.index, trade_count_by_class.values, color=['red', 'orange', 'yellow', 'lightgreen', 'green'])
axes[0, 1].set_title('Average Daily Trade Count by Classification')
axes[0, 1].set_ylabel('Average Trade Count')
axes[0, 1].tick_params(axis='x', rotation=45)

# Total volume by classification
volume_by_class = merged_df.groupby('classification')['total_volume'].mean().reindex(class_order, fill_value=0)
axes[1, 0].bar(volume_by_class.index, volume_by_class.values, color=['red', 'orange', 'yellow', 'lightgreen', 'green'])
axes[1, 0].set_title('Average Daily Volume by Classification')
axes[1, 0].set_ylabel('Average Volume (USD)')
axes[1, 0].tick_params(axis='x', rotation=45)

# Buy/Sell ratio by classification
buy_sell_by_class = merged_df.groupby('classification')['buy_sell_ratio'].mean().reindex(class_order, fill_value=0)
axes[1, 1].bar(buy_sell_by_class.index, buy_sell_by_class.values, color=['red', 'orange', 'yellow', 'lightgreen', 'green'])
axes[1, 1].set_title('Average Buy/Sell Ratio by Classification')
axes[1, 1].set_ylabel('Buy/Sell Ratio')
axes[1, 1].tick_params(axis='x', rotation=45)

plt.tight_layout()
plt.savefig('plots/performance_by_classification.png', dpi=300, bbox_inches='tight')
print("✓ Saved: plots/performance_by_classification.png")
plt.close()

# 5. Scatter: Fear/Greed Index vs PnL
plt.figure(figsize=(12, 6))
plt.scatter(merged_df['value'], merged_df['total_pnl'], alpha=0.5, s=50)
plt.xlabel('Fear & Greed Index Value')
plt.ylabel('Total Daily PnL (USD)')
plt.title('Fear & Greed Index vs Daily Trading PnL')
plt.grid(True, alpha=0.3)

# Add trend line
z = np.polyfit(merged_df['value'], merged_df['total_pnl'], 1)
p = np.poly1d(z)
plt.plot(merged_df['value'], p(merged_df['value']), "r--", alpha=0.8, linewidth=2, label=f'Trend line (slope={z[0]:.2f})')
plt.legend()
plt.tight_layout()
plt.savefig('plots/fear_greed_vs_pnl_scatter.png', dpi=300, bbox_inches='tight')
print("✓ Saved: plots/fear_greed_vs_pnl_scatter.png")
plt.close()

# 6. Distribution of PnL by Classification
plt.figure(figsize=(12, 6))
for classification in ['Extreme Fear', 'Fear', 'Neutral', 'Greed', 'Extreme Greed']:
    data = merged_df[merged_df['classification'] == classification]['total_pnl']
    if len(data) > 0:
        plt.hist(data, alpha=0.5, label=classification, bins=30)
plt.xlabel('Total Daily PnL (USD)')
plt.ylabel('Frequency')
plt.title('Distribution of Daily PnL by Fear/Greed Classification')
plt.legend()
plt.tight_layout()
plt.savefig('plots/pnl_distribution_by_classification.png', dpi=300, bbox_inches='tight')
print("✓ Saved: plots/pnl_distribution_by_classification.png")
plt.close()

# ============================================================================
# 7. INSIGHTS & RECOMMENDATIONS
# ============================================================================
print("\n7. KEY INSIGHTS & RECOMMENDATIONS...")
print("-" * 80)

# Calculate key metrics
corr_value_pnl = merged_df['value'].corr(merged_df['total_pnl'])
print(f"\n1. Correlation between Fear/Greed Index and Daily PnL: {corr_value_pnl:.4f}")

best_performing_class = performance_by_class['total_pnl']['mean'].idxmax()
worst_performing_class = performance_by_class['total_pnl']['mean'].idxmin()
print(f"\n2. Best performing period: {best_performing_class} (Avg PnL: ${performance_by_class.loc[best_performing_class, ('total_pnl', 'mean')]:.2f})")
print(f"   Worst performing period: {worst_performing_class} (Avg PnL: ${performance_by_class.loc[worst_performing_class, ('total_pnl', 'mean')]:.2f})")

avg_trades_fear = merged_df[merged_df['classification'].isin(['Fear', 'Extreme Fear'])]['trade_count'].mean()
avg_trades_greed = merged_df[merged_df['classification'].isin(['Greed', 'Extreme Greed'])]['trade_count'].mean()
print(f"\n3. Average daily trades:")
print(f"   - During Fear periods: {avg_trades_fear:.2f}")
print(f"   - During Greed periods: {avg_trades_greed:.2f}")

# ============================================================================
# 8. EXPORT RESULTS
# ============================================================================
print("\n8. EXPORTING RESULTS...")
print("-" * 80)

# Export merged dataset
merged_df.to_csv('merged_analysis_data.csv', index=False)
print("✓ Exported: merged_analysis_data.csv")

# Export summary statistics
summary_stats = {
    'metric': ['Correlation (Index vs PnL)', 'Best Period', 'Worst Period', 
               'Avg Trades (Fear)', 'Avg Trades (Greed)'],
    'value': [corr_value_pnl, best_performing_class, worst_performing_class,
              avg_trades_fear, avg_trades_greed]
}
summary_df = pd.DataFrame(summary_stats)
summary_df.to_csv('summary_statistics.csv', index=False)
print("✓ Exported: summary_statistics.csv")

print("\n" + "=" * 80)
print("ANALYSIS COMPLETE!")
print("=" * 80)
print("\nGenerated files:")
print("  - plots/fear_greed_index_timeline.png")
print("  - plots/daily_pnl_timeline.png")
print("  - plots/correlation_heatmap.png")
print("  - plots/performance_by_classification.png")
print("  - plots/fear_greed_vs_pnl_scatter.png")
print("  - plots/pnl_distribution_by_classification.png")
print("  - merged_analysis_data.csv")
print("  - summary_statistics.csv")
print("=" * 80)

