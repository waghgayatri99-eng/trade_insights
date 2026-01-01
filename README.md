# Data Science Task: Fear & Greed Index vs Trading Performance Analysis

## Overview
This project analyzes the relationship between the Fear & Greed Index and trading performance using historical trading data.

## Files
- `fear_greed_index.csv` - Fear & Greed Index data with timestamps, values, and classifications
- `historical_data.csv` - Historical trading data with execution prices, PnL, and trade details
- `data_analysis.py` - Main analysis script
- `requirements.txt` - Python package dependencies

## Installation

Install required packages:
```bash
pip install -r requirements.txt
```

## Usage

### Option 1: Run in Jupyter Notebook (Recommended)
1. Start Jupyter:
   ```bash
   jupyter notebook
   ```
2. Open `Data_Analysis.ipynb`
3. Run all cells (Cell → Run All)

### Option 2: Run as Python Script
```bash
python3 data_analysis.py
```

## Output

The script generates:
1. **Visualizations** (in `plots/` directory):
   - Fear & Greed Index timeline
   - Daily PnL timeline
   - Correlation heatmap
   - Performance by classification
   - Scatter plots
   - Distribution plots

2. **Data Files**:
   - `merged_analysis_data.csv` - Merged dataset with all metrics
   - `summary_statistics.csv` - Key statistics and insights

## Analysis Features

1. **Data Loading & Cleaning**
   - Loads both CSV files
   - Handles missing values
   - Converts date formats

2. **Data Preprocessing**
   - Calculates daily trading metrics (PnL, volume, trade counts)
   - Merges fear/greed index with trading data

3. **Exploratory Data Analysis**
   - Summary statistics
   - Correlation analysis
   - Performance by classification

4. **Statistical Analysis**
   - T-tests comparing Fear vs Greed periods
   - Performance metrics by classification

5. **Visualizations**
   - Time series plots
   - Correlation heatmaps
   - Bar charts
   - Scatter plots
   - Distribution plots

6. **Insights & Recommendations**
   - Key correlations
   - Best/worst performing periods
   - Trading patterns

## Key Metrics Analyzed

- **Fear & Greed Index**: Values from 0-100 with classifications
- **Trading PnL**: Daily profit and loss
- **Trade Volume**: Total USD volume per day
- **Trade Count**: Number of trades per day
- **Buy/Sell Ratio**: Ratio of buy to sell trades

## Notes

- Ensure both CSV files are in the same directory as the script
- The script creates a `plots/` directory automatically
- All outputs are saved in the current directory

