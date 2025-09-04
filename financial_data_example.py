"""
Financial Data Analysis Example
This program fetches stock data and saves it to both Excel and pandas DataFrame
"""

import pandas as pd
import yfinance as yf
from datetime import datetime, timedelta


def fetch_stock_data(symbol, days=30):
    """
    Fetch stock data for a given symbol and number of days
    """
    end_date = datetime.now()
    start_date = end_date - timedelta(days=days)

    try:
        stock = yf.Ticker(symbol)
        data = stock.history(start=start_date, end=end_date)

        if data.empty:
            print(f"No data found for symbol: {symbol}")
            return None

        # Add extra columns
        data["Price_Change"] = data["Close"] - data["Open"]
        data["Price_Change_Percent"] = (data["Price_Change"] / data["Open"]) * 100
        data = data.tz_convert(None)
        return data

    except Exception as e:
        print(f"Error fetching data: {e}")
        return None


def save_to_excel(dataframe, filename, symbol):
    """Save DataFrame to Excel file"""
    try:
        with pd.ExcelWriter(filename, engine="openpyxl") as writer:
            dataframe.to_excel(writer, sheet_name=symbol, index=True)
        print(f"Data saved to {filename}")
    except Exception as e:
        print(f"Error saving to Excel: {e}")


def analyze_data(dataframe, symbol):
    """Perform basic analysis on the stock data"""
    if dataframe is None or dataframe.empty:
        print("No data to analyze")
        return

    print(f"\n=== Analysis for {symbol} ===")
    print(f"Date range: {dataframe.index[0].strftime('%Y-%m-%d')} to {dataframe.index[-1].strftime('%Y-%m-%d')}")
    print(f"Total trading days: {len(dataframe)}")

    print(f"\nPrice Statistics:")
    print(f" Highest close: ${dataframe['Close'].max():.2f}")
    print(f" Lowest close: ${dataframe['Close'].min():.2f}")
    print(f" Average close: ${dataframe['Close'].mean():.2f}")
    print(f" Latest close: ${dataframe['Close'].iloc[-1]:.2f}")

    print(f"\nVolume Statistics:")
    print(f" Average daily volume: {dataframe['Volume'].mean():,.0f}")
    print(f" Highest volume day: {dataframe['Volume'].max():,.0f}")

    print(f"\nPrice Changes:")
    positive_days = (dataframe['Price_Change'] > 0).sum()
    negative_days = (dataframe['Price_Change'] < 0).sum()
    print(f" Positive days: {positive_days} ({positive_days/len(dataframe)*100:.1f}%)")
    print(f" Negative days: {negative_days} ({negative_days/len(dataframe)*100:.1f}%)")
    print(f" Biggest gain: {dataframe['Price_Change_Percent'].max():.2f}%")
    print(f" Biggest loss: {dataframe['Price_Change_Percent'].min():.2f}%")


def main():
    """Main function to demonstrate financial data analysis"""
    stock_symbols = ["AAPL", "MSFT", "GOOGL"]  # Apple, Microsoft, Google
    days_of_data = 30

    print("Financial Data Analysis Demo")
    print("=" * 40)

    for symbol in stock_symbols:
        print(f"\nProcessing {symbol}...")
        stock_data = fetch_stock_data(symbol, days_of_data)

        if stock_data is not None:
            excel_filename = f"{symbol}_stock_data.xlsx"
            save_to_excel(stock_data, excel_filename, symbol)
            analyze_data(stock_data, symbol)

            # Show first 5 rows
            print(f"\nFirst 5 days of data for {symbol}:")
            print(stock_data[["Open", "High", "Low", "Close", "Volume", "Price_Change_Percent"]].head())
            print("-" * 40)

    print("\nDemo completed! Check the Excel files in your project folder.")


if __name__ == "__main__":
    main()