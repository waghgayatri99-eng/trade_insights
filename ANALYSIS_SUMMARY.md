# Data Science Task - Analysis Summary

## Task Overview
Analysis of the relationship between Fear & Greed Index and trading performance using historical trading data.

## Datasets

### 1. Fear & Greed Index (`fear_greed_index.csv`)
- **Rows**: 2,645 records
- **Columns**:
  - `timestamp`: Unix timestamp
  - `value`: Fear & Greed Index value (0-100)
  - `classification`: Categorical (Extreme Fear, Fear, Neutral, Greed, Extreme Greed)
  - `date`: Date in YYYY-MM-DD format
- **Date Range**: 2018-02-01 to present
- **Purpose**: Market sentiment indicator

### 2. Historical Trading Data (`historical_data.csv`)
- **Rows**: 211,225 trades
- **Columns**:
  - `Account`: Wallet address
  - `Coin`: Trading pair/coin
  - `Execution Price`: Price at execution
  - `Size Tokens`: Token quantity
  - `Size USD`: USD value
  - `Side`: BUY or SELL
  - `Timestamp IST`: Date and time (DD-MM-YYYY HH:MM)
  - `Closed PnL`: Profit/Loss for closed positions
  - `Fee`: Transaction fee
  - And other metadata
- **Purpose**: Trading performance data

## Analysis Performed

### 1. Data Loading & Cleaning
- Load both CSV files
- Handle missing values
- Convert date formats for merging
- Validate data integrity

### 2. Data Preprocessing
- Calculate daily trading metrics:
  - Total daily PnL
  - Average PnL per trade
  - Trade count per day
  - Total volume (USD)
  - Total fees
  - Buy/Sell ratio
- Merge fear/greed index with trading data by date

### 3. Exploratory Data Analysis (EDA)
- Summary statistics for all key metrics
- Correlation analysis between:
  - Fear/Greed Index value
  - Trading PnL
  - Trade volume
  - Trade count
  - Buy/Sell ratio

### 4. Statistical Analysis
- Performance metrics by Fear/Greed classification:
  - Average PnL
  - Total PnL
  - Standard deviation
  - Trade count
  - Volume
- T-tests comparing Fear vs Greed periods
- Distribution analysis

### 5. Visualizations Generated

1. **Fear & Greed Index Timeline**
   - Shows index values over time
   - Color-coded by classification zones

2. **Daily PnL Timeline**
   - Trading performance over time
   - Identifies profitable/loss periods

3. **Correlation Heatmap**
   - Visual representation of relationships
   - Between all key metrics

4. **Performance by Classification**
   - Bar charts showing:
     - Average PnL by classification
     - Trade count by classification
     - Volume by classification
     - Buy/Sell ratio by classification

5. **Scatter Plot: Index vs PnL**
   - Direct relationship visualization
   - Trend line analysis

6. **PnL Distribution by Classification**
   - Histogram showing distribution
   - Comparison across classifications

### 6. Key Insights

The analysis will reveal:
- **Correlation**: Strength of relationship between Fear/Greed Index and trading performance
- **Best/Worst Periods**: Which market sentiment periods yield best trading results
- **Trading Patterns**: How trading behavior changes with market sentiment
- **Volume Analysis**: Trading volume patterns by sentiment
- **Buy/Sell Patterns**: Ratio changes across different market conditions

## Output Files

### Generated Visualizations (in `plots/` directory)
- `fear_greed_index_timeline.png`
- `daily_pnl_timeline.png`
- `correlation_heatmap.png`
- `performance_by_classification.png`
- `fear_greed_vs_pnl_scatter.png`
- `pnl_distribution_by_classification.png`

### Generated Data Files
- `merged_analysis_data.csv`: Complete merged dataset with all calculated metrics
- `summary_statistics.csv`: Key statistics and insights summary

## How to Run

1. **Install Dependencies**:
   ```bash
   pip install -r requirements.txt
   ```

2. **Run Analysis**:
   ```bash
   python3 data_analysis.py
   ```

3. **View Results**:
   - Check `plots/` directory for visualizations
   - Review CSV files for detailed data
   - Read console output for key insights

## Expected Findings

Based on typical market behavior, the analysis may reveal:
- **Negative correlation** between Fear periods and trading performance (fear = lower PnL)
- **Positive correlation** between Greed periods and trading performance (greed = higher PnL)
- **Higher volatility** during Extreme Fear/Extreme Greed periods
- **Volume patterns** that correlate with sentiment
- **Optimal trading conditions** based on sentiment levels

## Technical Notes

- Date merging uses daily aggregation (trades aggregated by date)
- Missing dates in either dataset are handled via inner join
- Statistical tests assume normal distribution (may need transformation)
- All monetary values are in USD
- Timestamps converted to IST (Indian Standard Time) for consistency

## Next Steps (Potential Extensions)

1. **Predictive Modeling**: Build models to predict PnL based on Fear/Greed Index
2. **Time Series Analysis**: ARIMA/Prophet models for forecasting
3. **Machine Learning**: Classification models for optimal entry/exit points
4. **Risk Analysis**: Value at Risk (VaR) calculations by sentiment
5. **Portfolio Optimization**: Optimal position sizing based on sentiment
6. **Sentiment Lag Analysis**: How sentiment affects future performance

## Contact

For questions or issues with the analysis, refer to the code comments in `data_analysis.py`.

