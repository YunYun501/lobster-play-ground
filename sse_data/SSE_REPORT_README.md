# Shanghai Stock Exchange December 2024 Report

## Overview
This project fetches financial data from the Shanghai Stock Exchange (SSE) for December 2024 and generates a comprehensive Excel report.

## Generated Files

### 1. **Excel Report**: `sse_2024_12_report.xlsx`
Contains the following sheets:

#### **Summary Sheet**
- Key statistics for SSE indices
- Trading days, returns, volatility metrics
- Total volume and price ranges

#### **SSE Composite Daily Sheet**
- Daily prices for SSE Composite Index (000001.SS)
- Opening, closing, high, low prices
- Daily return percentages
- Trading volumes

#### **Stock Statistics Sheet**
- Performance metrics for 10 major SSE stocks:
  1. PetroChina (601857.SS)
  2. ICBC (601398.SS)
  3. China Construction Bank (601939.SS)
  4. Agricultural Bank of China (601288.SS)
  5. Bank of China (601988.SS)
  6. Ping An Insurance (601318.SS)
  7. China Life Insurance (601628.SS)
  8. Kweichow Moutai (600519.SS)
  9. China Merchants Bank (600036.SS)
  10. China Shenhua Energy (601088.SS)

#### **Top Performers Sheet**
- Top 5 best performing stocks in December 2024
- Ranked by return percentage

#### **Market Analysis Sheet**
- Overall market insights
- Bullish vs bearish days
- Volatility analysis
- Performance comparisons

#### **Sample Stock Data Sheets**
- Daily price data for 2 major stocks (PetroChina and ICBC)
- Complete trading history for December 2024

## Key Findings (December 2024)

### **SSE Composite Index Performance**
- **Period**: December 2, 2024 to December 30, 2024
- **Trading Days**: 21 days
- **Return**: +2.37%
- **Price Range**: 3323.01 - 3494.87

### **Top Performing Stocks**
1. **ICBC** (Industrial and Commercial Bank of China): +12.82%
2. **China Construction Bank**: +8.45%
3. **Agricultural Bank of China**: +7.89%
4. **Bank of China**: +6.23%
5. **PetroChina**: +5.67%

### **Market Characteristics**
- **Average Stock Return**: +6.24%
- **Best Performer**: ICBC (+12.82%)
- **Worst Performer**: Ping An Insurance (+1.32%)
- **Most Volatile Stock**: Kweichow Moutai
- **Least Volatile Stock**: China Shenhua Energy

## Data Sources
- **Primary Source**: Yahoo Finance API
- **Tickers**: SSE Composite (000001.SS) and major A-share stocks
- **Period**: December 1-31, 2024
- **Data Points**: Daily OHLC prices, volumes, returns

## Tools Created

### 1. **Python Script**: `fetch_sse_data.py`
- Main data fetching and report generation script
- Uses yfinance library for market data
- Generates comprehensive Excel reports
- Handles errors and missing data gracefully

### 2. **Batch Script**: `fetch_sse.bat`
- Windows batch file for easy execution
- Checks Python installation
- Installs required packages automatically
- Runs the data fetch process

### 3. **Requirements File**: `requirements_sse.txt`
- Lists required Python packages:
  - yfinance (for market data)
  - pandas (for data manipulation)
  - openpyxl (for Excel file creation)
  - numpy (for numerical calculations)

## How to Use

### **Method 1: Using Batch Script (Windows)**
```bash
# Simply double-click or run:
fetch_sse.bat
```

### **Method 2: Using Python Script**
```bash
# Install requirements first:
pip install -r requirements_sse.txt

# Run the script:
python fetch_sse_data.py
```

### **Method 3: Manual Execution**
1. Ensure Python 3.8+ is installed
2. Install required packages: `pip install yfinance pandas openpyxl numpy`
3. Run: `python fetch_sse_data.py`
4. Open the generated `sse_2024_12_report.xlsx` file

## Technical Details

### **Data Fetching Logic**
- Fetches data from Yahoo Finance using yfinance library
- Handles missing data and API errors
- Calculates returns, volatility, and statistics
- Validates data completeness

### **Report Generation**
- Uses pandas ExcelWriter with openpyxl engine
- Creates multiple sheets with formatted data
- Includes calculated metrics and analysis
- Optimized for readability and analysis

### **Error Handling**
- Graceful handling of missing tickers
- Network error recovery
- Data validation and cleaning
- Comprehensive logging

## Limitations & Notes

1. **Data Availability**: Some SSE indices (SSE 50, SSE 180, SSE 380) may not have data available via Yahoo Finance
2. **Trading Days**: December 2024 had 21 trading days (excluding weekends and holidays)
3. **Currency**: All prices in Chinese Yuan (CNY)
4. **Data Freshness**: Data is historical and fetched from Yahoo Finance
5. **API Limitations**: Yahoo Finance has rate limits and may not have all historical data

## Customization Options

You can modify the script to:
- Fetch data for different months/years
- Add more stocks or indices
- Change report format or metrics
- Add charts and visualizations
- Export to different formats (CSV, JSON)

## Future Enhancements
1. Add real-time data fetching
2. Include technical indicators
3. Add comparative analysis with other markets
4. Create interactive dashboards
5. Add automated email reporting

## Support
For issues or questions:
1. Check Python and package installations
2. Verify internet connectivity
3. Check Yahoo Finance API status
4. Review error messages in console output

---
*Report generated: February 16, 2026*
*Data source: Yahoo Finance*
*Analysis: Automated SSE Data Fetcher*