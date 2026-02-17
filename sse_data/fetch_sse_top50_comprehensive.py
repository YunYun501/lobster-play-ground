#!/usr/bin/env python3
"""
Shanghai Stock Exchange Top 50 Stocks - Comprehensive Report
Fetches data for top 50 SSE stocks for December 2024
"""

import pandas as pd
import numpy as np
import yfinance as yf
import os
import warnings
warnings.filterwarnings('ignore')

def fetch_stock_data(ticker, start_date, end_date):
    """Fetch stock data from Yahoo Finance"""
    try:
        print(f"  Fetching {ticker:15}...", end="")
        stock = yf.Ticker(ticker)
        data = stock.history(start=start_date, end=end_date)
        if not data.empty:
            print(f" [OK] {len(data):2} days")
            return data
        else:
            print(f" [NO DATA]")
            return None
    except Exception as e:
        print(f" [ERROR: {str(e)[:40]}]")
        return None

def main():
    print("=" * 80)
    print("SHANGHAI STOCK EXCHANGE TOP 50 STOCKS - COMPREHENSIVE REPORT")
    print("Fetching data for December 2024")
    print("=" * 80)
    
    # Define date range
    start_date = "2024-12-01"
    end_date = "2024-12-31"
    
    # Top 50 SSE stocks (focus on Shanghai Exchange .SS tickers)
    top_50_stocks = {
        # Banking & Financial Services
        'ICBC': '601398.SS',
        'China Construction Bank': '601939.SS',
        'Agricultural Bank of China': '601288.SS',
        'Bank of China': '601988.SS',
        'Bank of Communications': '601328.SS',
        'China Merchants Bank': '600036.SS',
        'Industrial Bank': '601166.SS',
        'Shanghai Pudong Development Bank': '600000.SS',
        'China CITIC Bank': '601998.SS',
        'China Minsheng Bank': '600016.SS',
        
        # Insurance
        'Ping An Insurance': '601318.SS',
        'China Life Insurance': '601628.SS',
        'China Pacific Insurance': '601601.SS',
        'New China Life Insurance': '601336.SS',
        'People Insurance Company': '601319.SS',
        
        # Energy & Resources
        'PetroChina': '601857.SS',
        'Sinopec': '600028.SS',
        'China Shenhua Energy': '601088.SS',
        'China Coal Energy': '601898.SS',
        'CNOOC': '600938.SS',
        
        # Consumer & Retail
        'Kweichow Moutai': '600519.SS',
        'Foshan Haitian Flavouring': '603288.SS',
        'Jiangsu Yanghe Brewery': '600809.SS',
        
        # Technology & Manufacturing
        'Haier Smart Home': '600690.SS',
        'ZTE Corporation': '000063.SZ',
        'BOE Technology': '000725.SZ',
        
        # Automotive
        'SAIC Motor': '600104.SS',
        'BYD Company': '002594.SZ',
        'Great Wall Motor': '601633.SS',
        
        # Real Estate & Construction
        'Poly Developments': '600048.SS',
        'China Vanke': '000002.SZ',
        
        # Pharmaceuticals & Healthcare
        'Jiangsu Hengrui Medicine': '600276.SS',
        'Yunnan Baiyao Group': '000538.SZ',
        'Shanghai Fosun Pharmaceutical': '600196.SS',
        
        # Transportation & Logistics
        'China Railway Group': '601390.SS',
        'China Railway Construction': '601186.SS',
        'China Communications Construction': '601800.SS',
        'COSCO Shipping': '601919.SS',
        
        # Utilities
        'China Yangtze Power': '600900.SS',
        'China Three Gorges Renewables': '600905.SS',
        'State Power Investment': '600886.SS',
        
        # Telecommunications
        'China Mobile': '00941.HK',
        'China Telecom': '00728.HK',
        'China Unicom': '00762.HK',
        
        # Additional major stocks to reach ~50
        'China Everbright Bank': '601818.SS',
        'Huatai Securities': '601688.SS',
        'CITIC Securities': '600030.SS',
        'China International Travel Service': '601888.SS',
        'Wanhua Chemical': '600309.SS',
        'Zijin Mining': '601899.SS',
        'China Northern Rare Earth': '600111.SS',
        'China National Software': '600536.SS',
        'Tsingtao Brewery': '600600.SS',
        'Inner Mongolia Yili Industrial': '600887.SS',
        'Jiangxi Copper': '600362.SS',
        'Aluminum Corporation of China': '601600.SS',
        'China Cosco Shipping': '601919.SS',
        'China Railway Signal': '688009.SS',
        'China Tourism Group': '601888.SS'
    }
    
    # SSE Composite Index
    sse_index = {'SSE Composite': '000001.SS'}
    
    print(f"[INFO] Fetching SSE data for {start_date} to {end_date}")
    print("=" * 80)
    
    # Fetch SSE Composite Index
    print("[INFO] Fetching SSE Composite Index:")
    index_data = {}
    for index_name, ticker in sse_index.items():
        data = fetch_stock_data(ticker, start_date, end_date)
        if data is not None:
            index_data[index_name] = data
    
    # Fetch top 50 stocks
    print(f"\n[INFO] Fetching Top 50 SSE Stocks:")
    stock_data = {}
    successful_stocks = 0
    
    for stock_name, ticker in top_50_stocks.items():
        data = fetch_stock_data(ticker, start_date, end_date)
        if data is not None:
            stock_data[stock_name] = {
                'data': data,
                'ticker': ticker
            }
            successful_stocks += 1
    
    print(f"\n[INFO] Successfully fetched {successful_stocks} out of {len(top_50_stocks)} stocks")
    
    if successful_stocks == 0:
        print("[ERROR] No data fetched. Exiting.")
        return
    
    # Calculate statistics
    print("\n[INFO] Calculating statistics...")
    
    # Index statistics
    index_stats = {}
    for index_name, data in index_data.items():
        if data is not None:
            daily_returns = data['Close'].pct_change().dropna()
            index_stats[index_name] = {
                'start_date': data.index[0].strftime('%Y-%m-%d'),
                'end_date': data.index[-1].strftime('%Y-%m-%d'),
                'days': len(data),
                'open_first': data['Open'].iloc[0],
                'close_last': data['Close'].iloc[-1],
                'high_max': data['High'].max(),
                'low_min': data['Low'].min(),
                'volume_total': data['Volume'].sum(),
                'return_percent': ((data['Close'].iloc[-1] - data['Open'].iloc[0]) / data['Open'].iloc[0]) * 100,
                'volatility_annual': daily_returns.std() * np.sqrt(252) * 100,
                'positive_days': (daily_returns > 0).sum(),
                'negative_days': (daily_returns < 0).sum()
            }
    
    # Stock statistics
    stock_stats = {}
    for stock_name, stock_info in stock_data.items():
        data = stock_info['data']
        if data is not None:
            daily_returns = data['Close'].pct_change().dropna()
            stock_stats[stock_name] = {
                'ticker': stock_info['ticker'],
                'start_date': data.index[0].strftime('%Y-%m-%d'),
                'end_date': data.index[-1].strftime('%Y-%m-%d'),
                'days': len(data),
                'start_price': data['Open'].iloc[0],
                'end_price': data['Close'].iloc[-1],
                'high_price': data['High'].max(),
                'low_price': data['Low'].min(),
                'return_percent': ((data['Close'].iloc[-1] - data['Open'].iloc[0]) / data['Open'].iloc[0]) * 100,
                'avg_volume': data['Volume'].mean(),
                'total_volume': data['Volume'].sum(),
                'volatility_annual': daily_returns.std() * np.sqrt(252) * 100,
                'positive_days': (daily_returns > 0).sum(),
                'negative_days': (daily_returns < 0).sum(),
                'max_daily_gain': daily_returns.max() * 100,
                'max_daily_loss': daily_returns.min() * 100
            }
    
    # Generate Excel report
    output_file = "sse_top50_dec_2024_comprehensive.xlsx"
    print(f"\n[INFO] Generating comprehensive Excel report: {output_file}")
    
    try:
        with pd.ExcelWriter(output_file, engine='openpyxl') as writer:
            # 1. Executive Summary
            summary_data = []
            if 'SSE Composite' in index_stats:
                sse = index_stats['SSE Composite']
                summary_data.append({
                    'Metric': 'Report Period',
                    'Value': f"{sse['start_date']} to {sse['end_date']}"
                })
                summary_data.append({
                    'Metric': 'Trading Days',
                    'Value': sse['days']
                })
                summary_data.append({
                    'Metric': 'SSE Composite Return',
                    'Value': f"{sse['return_percent']:.2f}%"
                })
                summary_data.append({
                    'Metric': 'SSE Composite Volatility',
                    'Value': f"{sse['volatility_annual']:.2f}%"
                })
            
            summary_data.append({
                'Metric': 'Stocks Successfully Fetched',
                'Value': f"{successful_stocks} / {len(top_50_stocks)}"
            })
            
            if stock_stats:
                returns = [s['return_percent'] for s in stock_stats.values()]
                summary_data.append({
                    'Metric': 'Average Stock Return',
                    'Value': f"{np.mean(returns):.2f}%"
                })
                summary_data.append({
                    'Metric': 'Median Stock Return',
                    'Value': f"{np.median(returns):.2f}%"
                })
                best_stock = max(stock_stats.items(), key=lambda x: x[1]['return_percent'])
                worst_stock = min(stock_stats.items(), key=lambda x: x[1]['return_percent'])
                summary_data.append({
                    'Metric': 'Best Performing Stock',
                    'Value': f"{best_stock[0]} ({best_stock[1]['return_percent']:.2f}%)"
                })
                summary_data.append({
                    'Metric': 'Worst Performing Stock',
                    'Value': f"{worst_stock[0]} ({worst_stock[1]['return_percent']:.2f}%)"
                })
            
            summary_df = pd.DataFrame(summary_data)
            summary_df.to_excel(writer, sheet_name='Executive Summary', index=False)
            
            # 2. All Stocks Performance
            stocks_data = []
            for stock_name, stat in stock_stats.items():
                stocks_data.append({
                    'Stock': stock_name,
                    'Ticker': stat['ticker'],
                    'Start Price': f"{stat['start_price']:.2f}",
                    'End Price': f"{stat['end_price']:.2f}",
                    'Return %': f"{stat['return_percent']:.2f}%",
                    'High Price': f"{stat['high_price']:.2f}",
                    'Low Price': f"{stat['low_price']:.2f}",
                    'Price Change': f"{stat['end_price'] - stat['start_price']:.2f}",
                    'Avg Daily Volume': f"{stat['avg_volume']:,.0f}",
                    'Total Volume': f"{stat['total_volume']:,.0f}",
                    'Volatility (Annual)': f"{stat['volatility_annual']:.2f}%",
                    'Positive Days': stat['positive_days'],
                    'Negative Days': stat['negative_days']
                })
            
            stocks_df = pd.DataFrame(stocks_data)
            stocks_df = stocks_df.sort_values('Return %', key=lambda x: x.str.rstrip('%').astype(float), ascending=False)
            stocks_df.insert(0, 'Rank', range(1, len(stocks_df) + 1))
            stocks_df.to_excel(writer, sheet_name='All Stocks Performance', index=False)
            
            # 3. Top 20 Performers
            top_20 = stocks_df.head(20)
            top_20.to_excel(writer, sheet_name='Top 20 Performers', index=False)
            
            # 4. Bottom 20 Performers
            bottom_20 = stocks_df.tail(20)
            bottom_20.to_excel(writer, sheet_name='Bottom 20 Performers', index=False)
            
            # 5. Volatility Analysis
            volatility_df = stocks_df.copy()
            volatility_df = volatility_df.sort_values('Volatility (Annual)', 
                                                    key=lambda x: x.str.rstrip('%').astype(float), 
                                                    ascending=False)
            volatility_df.to_excel(writer, sheet_name='Volatility Analysis', index=False)
            
            # 6. Volume Analysis
            volume_df = stocks_df.copy()
            volume_df['Avg Daily Volume Num'] = volume_df['Avg Daily Volume'].str.replace(',', '').astype(float)
            volume_df = volume_df.sort_values('Avg Daily Volume Num', ascending=False)
            volume_df = volume_df.drop('Avg Daily Volume Num', axis=1)
            volume_df.insert(0, 'Volume Rank', range(1, len(volume_df) + 1))
            volume_df.to_excel(writer, sheet_name='Volume Analysis', index=False)
            
            # 7. SSE Composite Daily Data
            if 'SSE Composite' in index_data:
                sse_daily = index_data['SSE Composite'].copy()
                sse_daily.reset_index(inplace=True)
                sse_daily['Date'] = sse_daily['Date'].dt.strftime('%Y-%m-%d')
                sse_daily['Daily Return %'] = sse_daily['Close'].pct_change() * 100
                sse_daily['Volume (M)'] = sse_daily['Volume'] / 1_000_000
                sse_daily.to_excel(writer, sheet_name='SSE Composite Daily', index=False)
            
            # 8. Daily Data for Top 10 Stocks
            top_10_stocks = stocks_df.head(10)['Stock'].tolist()
            for i, stock_name in enumerate(top_10_stocks[:5]):  # Limit to 5 to avoid too many sheets
                if stock_name in stock_data:
                    data = stock_data[stock_name]['data'].copy()
                    data.reset_index(inplace=True)
                    data['Date'] = data['Date'].dt.strftime('%Y-%m-%d')
                    data['Daily Return %'] = data['Close'].pct_change() * 100
                    data['Volume (M)'] = data['Volume'] / 1_000_000
                    sheet_name = f"{stock_name[:20]} Daily"
                    data.to_excel(writer, sheet_name=sheet_name, index=False)
            
            # 9. Performance by Price Range
            price_ranges = []
            for stock_name, stat in stock_stats.items():
                price = stat['start_price']
                if price < 10:
                    range_name = 'Under 10'
                elif price < 50:
                    range_name = '10-50'
                elif price < 100:
                    range_name = '50-100'
                else:
                    range_name = 'Over 100'
                
                price_ranges.append({
                    'Stock': stock_name,
                    'Price Range': range_name,
                    'Start Price': f"{stat['start_price']:.2f}",
                    'Return %': f"{stat['return_percent']:.2f}%"
                })
            
            price_range_df = pd.DataFrame(price_ranges)
            price_range_df.to_excel(writer, sheet_name='Performance by Price', index=False)
            
            # 10. Monthly Statistics
            monthly_stats = []
            if stock_stats:
                returns = [s['return_percent'] for s in stock_stats.values()]
                monthly_stats.append({
                    'Statistic': 'Number of Stocks',
                    'Value': len(stock_stats)
                })
                monthly_stats.append({
                    'Statistic': 'Average Return',
                    'Value': f"{np.mean(returns):.2f}%"
                })
                monthly_stats.append({
                    'Statistic': 'Median Return',
                    'Value': f"{np.median(returns):.2f}%"
                })
                monthly_stats.append({
                    'Statistic': 'Maximum Return',
                    'Value': f"{max(returns):.2f}%"
                })
                monthly_stats.append({
                    'Statistic': 'Minimum Return',
                    'Value': f"{min(returns):.2f}%"
                })
                monthly_stats.append({
                    'Statistic': 'Return Standard Deviation',
                    'Value': f"{np.std(returns):.2f}%"
                })
                monthly_stats.append({
                    'Statistic': 'Positive Returns',
                    'Value': f"{sum(1 for r in returns if r > 0)} stocks"
                })
                monthly_stats.append({
                    'Statistic': 'Negative Returns',
                    'Value': f"{sum(1 for r in returns if r < 0)} stocks"
                })
            
            monthly_df = pd.DataFrame(monthly_stats)
            monthly_df.to_excel(writer, sheet_name='Monthly Statistics', index=False)
        
        file_size = os.path.getsize(output_file)
        print(f"[SUCCESS] Comprehensive Excel report generated: {output_file}")
        print(f"[INFO] File size: {file_size:,} bytes")
        
        # Print final summary
        print("\n" + "=" * 80)
        print("REPORT COMPLETED SUCCESSFULLY")
        print("=" * 80)
        print(f"Report file: {output_file}")
        print(f"Total sheets: 10")
        print(f"Stocks analyzed: {successful_stocks}")
        
        if 'SSE Composite' in index_stats:
            sse = index_stats['SSE Composite']
            print(f"\nSSE Composite Index:")
            print(f"  Return: {sse['return_percent']:.2f}%")
            print(f"  Period: {sse['start_date']} to {sse['end_date']}")
            print(f"  Trading Days: {sse['days']}")
        
        if stock_stats:
            returns = [s['return_percent'] for s in stock_stats.values()]
            print(f"\nStock Performance Summary:")
            print(f"  Average Return: {np.mean(returns):.2f}%")
            print(f"  Best Performer: {max(stock_stats.items(), key=lambda x: x[1]['return_percent'])[0]} ({max(returns):.2f}%)")
            print(f"  Worst Performer: {min(stock_stats.items(), key=lambda x: x[1]['return_percent'])[0]} ({min(returns):.2f}%)")
        
        print("\nReport contains the following sheets:")
        print("1. Executive Summary - Key metrics and overview")
        print("2. All Stocks Performance - Complete performance data for all stocks")
        print("3. Top 20 Performers - Best performing stocks")
        print("4. Bottom 20 Performers - Worst performing stocks")
        print("5. Volatility Analysis - Stocks ranked by volatility")
        print("6. Volume Analysis - Stocks ranked by trading volume")
        print("7. SSE Composite Daily - Daily index data")
        print("8. Daily Data - Daily prices for top 5 stocks")
        print("9. Performance by Price - Analysis by price ranges")
        print("10. Monthly Statistics - Statistical summary")
        
    except Exception as e:
        print(f"[ERROR] Failed to generate Excel report: {e}")
        import traceback
        traceback.print_exc()

if __name__ == "__main__":
    main()