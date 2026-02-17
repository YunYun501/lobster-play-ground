#!/usr/bin/env python3
"""
Shanghai Stock Exchange Data Fetcher
Fetches SSE data for December 2024 and generates Excel report
"""

import pandas as pd
import numpy as np
import yfinance as yf
from datetime import datetime, timedelta
import os
import sys
from typing import Dict, List, Optional
import warnings
warnings.filterwarnings('ignore')

class SSEDataFetcher:
    """Fetch Shanghai Stock Exchange data and generate Excel reports"""
    
    def __init__(self):
        self.sse_indices = {
            'SSE Composite': '000001.SS',
            'SSE 50': '000016.SS',
            'SSE 180': '000010.SS',
            'SSE 380': '000009.SS'
        }
        
        # Major SSE stocks (A-shares)
        self.major_stocks = {
            'PetroChina': '601857.SS',
            'ICBC': '601398.SS',
            'China Construction Bank': '601939.SS',
            'Agricultural Bank of China': '601288.SS',
            'Bank of China': '601988.SS',
            'Ping An Insurance': '601318.SS',
            'China Life Insurance': '601628.SS',
            'Kweichow Moutai': '600519.SS',
            'China Merchants Bank': '600036.SS',
            'China Shenhua Energy': '601088.SS'
        }
        
    def fetch_yahoo_data(self, ticker: str, start_date: str, end_date: str) -> pd.DataFrame:
        """Fetch data from Yahoo Finance"""
        try:
            print(f"  Fetching {ticker}...", end="")
            stock = yf.Ticker(ticker)
            data = stock.history(start=start_date, end=end_date)
            if not data.empty:
                print(f" [OK] {len(data)} days")
            else:
                print(f" [NO DATA]")
            return data
        except Exception as e:
            print(f" [ERROR: {str(e)[:50]}]")
            return pd.DataFrame()
    
    def fetch_sse_data(self, year: int = 2024, month: int = 12) -> Dict:
        """Fetch SSE data for specific month"""
        start_date = f"{year}-{month:02d}-01"
        if month == 12:
            end_date = f"{year}-12-31"
        else:
            end_date = f"{year}-{month+1:02d}-01"
        
        print(f"[INFO] Fetching SSE data for {start_date} to {end_date}")
        print("=" * 60)
        
        results = {}
        
        # Fetch index data
        print("[INFO] Fetching SSE Indices:")
        for index_name, ticker in self.sse_indices.items():
            data = self.fetch_yahoo_data(ticker, start_date, end_date)
            if not data.empty:
                results[index_name] = data
        
        # Fetch major stocks data
        print("\n[INFO] Fetching Major SSE Stocks:")
        stock_data = {}
        for stock_name, ticker in self.major_stocks.items():
            data = self.fetch_yahoo_data(ticker, start_date, end_date)
            if not data.empty:
                stock_data[stock_name] = data
        
        results['stocks'] = stock_data
        
        return results
    
    def calculate_statistics(self, data_dict: Dict) -> Dict:
        """Calculate statistics for the fetched data"""
        stats = {}
        
        for index_name, data in data_dict.items():
            if index_name == 'stocks':
                continue
                
            if not data.empty:
                stats[index_name] = {
                    'start_date': data.index[0].strftime('%Y-%m-%d'),
                    'end_date': data.index[-1].strftime('%Y-%m-%d'),
                    'days': len(data),
                    'open_first': data['Open'].iloc[0],
                    'close_last': data['Close'].iloc[-1],
                    'high_max': data['High'].max(),
                    'low_min': data['Low'].min(),
                    'volume_total': data['Volume'].sum(),
                    'return_percent': ((data['Close'].iloc[-1] - data['Open'].iloc[0]) / data['Open'].iloc[0]) * 100,
                    'volatility': data['Close'].pct_change().std() * np.sqrt(252) * 100
                }
        
        # Calculate stock statistics
        stock_stats = {}
        if 'stocks' in data_dict:
            for stock_name, data in data_dict['stocks'].items():
                if not data.empty:
                    stock_stats[stock_name] = {
                        'ticker': self.major_stocks.get(stock_name, ''),
                        'start_price': data['Open'].iloc[0],
                        'end_price': data['Close'].iloc[-1],
                        'return_percent': ((data['Close'].iloc[-1] - data['Open'].iloc[0]) / data['Open'].iloc[0]) * 100,
                        'avg_volume': data['Volume'].mean(),
                        'max_price': data['High'].max(),
                        'min_price': data['Low'].min(),
                        'volatility': data['Close'].pct_change().std() * np.sqrt(252) * 100
                    }
        
        stats['stock_statistics'] = stock_stats
        
        return stats
    
    def generate_excel_report(self, data_dict: Dict, stats: Dict, output_path: str = "sse_dec_2024_report.xlsx"):
        """Generate comprehensive Excel report"""
        print(f"\n[INFO] Generating Excel report: {output_path}")
        
        try:
            with pd.ExcelWriter(output_path, engine='openpyxl') as writer:
                # 1. Summary sheet
                summary_data = []
                for index_name, stat in stats.items():
                    if index_name == 'stock_statistics':
                        continue
                    summary_data.append({
                        'Index': index_name,
                        'Start Date': stat['start_date'],
                        'End Date': stat['end_date'],
                        'Trading Days': stat['days'],
                        'Starting Value': f"{stat['open_first']:.2f}",
                        'Ending Value': f"{stat['close_last']:.2f}",
                        'Return %': f"{stat['return_percent']:.2f}%",
                        'Max Value': f"{stat['high_max']:.2f}",
                        'Min Value': f"{stat['low_min']:.2f}",
                        'Total Volume': f"{stat['volume_total']:,.0f}",
                        'Volatility (Annualized)': f"{stat['volatility']:.2f}%"
                    })
                
                summary_df = pd.DataFrame(summary_data)
                summary_df.to_excel(writer, sheet_name='Summary', index=False)
                
                # 2. SSE Composite Index daily data
                if 'SSE Composite' in data_dict:
                    sse_data = data_dict['SSE Composite'].copy()
                    sse_data.reset_index(inplace=True)
                    sse_data['Date'] = sse_data['Date'].dt.strftime('%Y-%m-%d')
                    sse_data['Daily Return %'] = sse_data['Close'].pct_change() * 100
                    sse_data.to_excel(writer, sheet_name='SSE Composite Daily', index=False)
                
                # 3. Stock statistics
                if 'stock_statistics' in stats:
                    stock_stats_list = []
                    for stock_name, stat in stats['stock_statistics'].items():
                        stock_stats_list.append({
                            'Stock': stock_name,
                            'Ticker': stat['ticker'],
                            'Start Price': f"{stat['start_price']:.2f}",
                            'End Price': f"{stat['end_price']:.2f}",
                            'Return %': f"{stat['return_percent']:.2f}%",
                            'Max Price': f"{stat['max_price']:.2f}",
                            'Min Price': f"{stat['min_price']:.2f}",
                            'Avg Daily Volume': f"{stat['avg_volume']:,.0f}",
                            'Volatility (Annualized)': f"{stat['volatility']:.2f}%"
                        })
                    
                    stock_stats_df = pd.DataFrame(stock_stats_list)
                    stock_stats_df.to_excel(writer, sheet_name='Stock Statistics', index=False)
                
                # 4. Top 5 performing stocks
                if 'stock_statistics' in stats:
                    stock_returns = [(name, stat['return_percent']) 
                                    for name, stat in stats['stock_statistics'].items()]
                    stock_returns.sort(key=lambda x: x[1], reverse=True)
                    
                    top_performers = []
                    for i, (name, return_pct) in enumerate(stock_returns[:5], 1):
                        top_performers.append({
                            'Rank': i,
                            'Stock': name,
                            'Return %': f"{return_pct:.2f}%",
                            'Ticker': stats['stock_statistics'][name]['ticker']
                        })
                    
                    top_df = pd.DataFrame(top_performers)
                    top_df.to_excel(writer, sheet_name='Top Performers', index=False)
                
                # 5. Market analysis
                analysis_data = {
                    'Metric': [
                        'Report Period',
                        'Total Trading Days',
                        'SSE Composite Return',
                        'Average Stock Return',
                        'Total Stocks Analyzed',
                        'Best Performing Stock',
                        'Worst Performing Stock',
                        'Highest Volatility Stock',
                        'Lowest Volatility Stock'
                    ],
                    'Value': []
                }
                
                # Calculate analysis metrics
                if 'SSE Composite' in data_dict and 'stock_statistics' in stats:
                    sse_data = data_dict['SSE Composite']
                    total_days = len(sse_data)
                    
                    # Get best and worst stocks
                    stock_items = list(stats['stock_statistics'].items())
                    if stock_items:
                        best_stock = max(stock_items, key=lambda x: x[1]['return_percent'])
                        worst_stock = min(stock_items, key=lambda x: x[1]['return_percent'])
                        highest_vol = max(stock_items, key=lambda x: x[1]['volatility'])
                        lowest_vol = min(stock_items, key=lambda x: x[1]['volatility'])
                        
                        avg_return = np.mean([s[1]['return_percent'] for s in stock_items])
                        
                        analysis_data['Value'] = [
                            'December 2024',
                            str(total_days),
                            f"{stats.get('SSE Composite', {}).get('return_percent', 0):.2f}%",
                            f"{avg_return:.2f}%",
                            str(len(stock_items)),
                            f"{best_stock[0]} ({best_stock[1]['return_percent']:.2f}%)",
                            f"{worst_stock[0]} ({worst_stock[1]['return_percent']:.2f}%)",
                            f"{highest_vol[0]} ({highest_vol[1]['volatility']:.2f}%)",
                            f"{lowest_vol[0]} ({lowest_vol[1]['volatility']:.2f}%)"
                        ]
                
                analysis_df = pd.DataFrame(analysis_data)
                analysis_df.to_excel(writer, sheet_name='Market Analysis', index=False)
                
                # 6. Sample stock data (first 2 stocks)
                if 'stocks' in data_dict:
                    stock_count = 0
                    for stock_name, data in data_dict['stocks'].items():
                        if stock_count < 2:
                            stock_data = data.copy()
                            stock_data.reset_index(inplace=True)
                            stock_data['Date'] = stock_data['Date'].dt.strftime('%Y-%m-%d')
                            stock_data['Daily Return %'] = stock_data['Close'].pct_change() * 100
                            sheet_name = f"{stock_name[:28]}"
                            stock_data.to_excel(writer, sheet_name=sheet_name, index=False)
                            stock_count += 1
            
            print(f"[SUCCESS] Excel report generated: {output_path}")
            file_size = os.path.getsize(output_path)
            print(f"[INFO] File size: {file_size:,} bytes")
            
            return output_path
            
        except Exception as e:
            print(f"[ERROR] Failed to generate Excel report: {e}")
            return None
    
    def run(self, year: int = 2024, month: int = 12):
        """Main execution method"""
        print("=" * 60)
        print("SHANGHAI STOCK EXCHANGE DATA FETCHER")
        print(f"Fetching data for {month}/{year}")
        print("=" * 60)
        
        try:
            # Check if required packages are installed
            try:
                import yfinance
                import pandas
                import openpyxl
                import numpy
            except ImportError as e:
                print(f"[ERROR] Missing required package: {e}")
                print("\nPlease install required packages:")
                print("pip install yfinance pandas openpyxl numpy")
                return
            
            # Fetch data
            data_dict = self.fetch_sse_data(year, month)
            
            if not data_dict:
                print("[ERROR] No data fetched. Please check internet connection.")
                return
            
            # Calculate statistics
            stats = self.calculate_statistics(data_dict)
            
            # Generate report
            output_file = f"sse_{year}_{month:02d}_report.xlsx"
            report_path = self.generate_excel_report(data_dict, stats, output_file)
            
            if report_path:
                # Print summary
                print("\n" + "=" * 60)
                print("REPORT SUMMARY")
                print("=" * 60)
                
                if 'SSE Composite' in stats:
                    sse_stat = stats['SSE Composite']
                    print(f"SSE Composite Index:")
                    print(f"  Period: {sse_stat['start_date']} to {sse_stat['end_date']}")
                    print(f"  Return: {sse_stat['return_percent']:.2f}%")
                    print(f"  Trading Days: {sse_stat['days']}")
                    print(f"  Range: {sse_stat['low_min']:.2f} - {sse_stat['high_max']:.2f}")
                
                if 'stock_statistics' in stats and stats['stock_statistics']:
                    print(f"\nStocks Analyzed: {len(stats['stock_statistics'])}")
                    best_stock = max(stats['stock_statistics'].items(), 
                                   key=lambda x: x[1]['return_percent'])
                    worst_stock = min(stats['stock_statistics'].items(), 
                                    key=lambda x: x[1]['return_percent'])
                    print(f"Best Performer: {best_stock[0]} ({best_stock[1]['return_percent']:.2f}%)")
                    print(f"Worst Performer: {worst_stock[0]} ({worst_stock[1]['return_percent']:.2f}%)")
                
                print(f"\n[SUCCESS] Report saved to: {report_path}")
                print("\nReport contains the following sheets:")
                print("1. Summary - Key statistics for all indices")
                print("2. SSE Composite Daily - Daily prices and returns")
                print("3. Stock Statistics - Performance metrics for all stocks")
                print("4. Top Performers - Best 5 performing stocks")
                print("5. Market Analysis - Overall market insights")
                print("6. Sample stock data - Daily data for 2 major stocks")
            
        except Exception as e:
            print(f"[ERROR] Failed to generate report: {str(e)}")
            import traceback
            traceback.print_exc()

def main():
    """Main function"""
    fetcher = SSEDataFetcher()
    
    # Fetch data for December 2024
    fetcher.run(year=2024, month=12)
    
    print("\n" + "=" * 60)
    print("INSTRUCTIONS:")
    print("=" * 60)
    print("1. Open the generated Excel file: sse_2024_12_report.xlsx")
    print("2. Review the Summary sheet for key metrics")
    print("3. Check Stock Statistics for individual stock performance")
    print("4. See Market Analysis for overall insights")
    print("5. Daily data is available in other sheets")
    print("\nNote: Data is fetched from Yahoo Finance API")
    print("      Some data may not be available for all tickers")

if __name__ == "__main__":
    main()