"""
Data Fetcher Module
Fetches and processes Toronto Stock Exchange (TSX) data using yfinance
"""

import yfinance as yf
import pandas as pd
import numpy as np
from datetime import datetime, timedelta
import logging

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)


class TSXDataFetcher:
    """Fetches and processes TSX stock data"""
    
    # Major TSX stocks
    TSX_STOCKS = {
        'banks': ['RY.TO', 'TD.TO', 'BNS.TO', 'CM.TO', 'BMO.TO'],
        'energy': ['CNQ.TO', 'SU.TO', 'CVE.TO'],
        'mining': ['ABX.TO', 'WPM.TO'],
        'tech_telecom': ['BCE.TO', 'RCI.B.TO', 'LSPD.TO'],
    }
    
    def __init__(self, period='5y', interval='1d'):
        """
        Initialize data fetcher
        
        Parameters:
        -----------
        period : str
            Historical data period (e.g., '5y', '1y', '6mo')
        interval : str
            Data interval ('1d', '1wk', '1mo')
        """
        self.period = period
        self.interval = interval
        self.data_cache = {}
    
    def fetch_stock_data(self, symbol, period=None, interval=None):
        """
        Fetch data for a single stock
        
        Parameters:
        -----------
        symbol : str
            Stock symbol (e.g., 'RY.TO')
        period : str, optional
            Override default period
        interval : str, optional
            Override default interval
            
        Returns:
        --------
        pd.DataFrame
            DataFrame with OHLCV data
        """
        period = period or self.period
        interval = interval or self.interval
        
        try:
            logger.info(f"Fetching data for {symbol}...")
            data = yf.download(symbol, period=period, interval=interval, progress=False)
            
            if data.empty:
                logger.warning(f"No data found for {symbol}")
                return None
            
            # Cache the data
            self.data_cache[symbol] = data
            logger.info(f"Successfully fetched {len(data)} records for {symbol}")
            return data
        
        except Exception as e:
            logger.error(f"Error fetching data for {symbol}: {str(e)}")
            return None
    
    def fetch_multiple_stocks(self, symbols, period=None, interval=None):
        """
        Fetch data for multiple stocks
        
        Parameters:
        -----------
        symbols : list
            List of stock symbols
        period : str, optional
            Override default period
        interval : str, optional
            Override default interval
            
        Returns:
        --------
        dict
            Dictionary of DataFrames {symbol: DataFrame}
        """
        data_dict = {}
        for symbol in symbols:
            data = self.fetch_stock_data(symbol, period=period, interval=interval)
            if data is not None:
                data_dict[symbol] = data
        
        return data_dict
    
    def fetch_portfolio(self, portfolio_name='default', period=None):
        """
        Fetch data for predefined portfolio
        
        Parameters:
        -----------
        portfolio_name : str
            Portfolio name ('default', 'banks', 'energy', etc.)
        period : str, optional
            Override default period
            
        Returns:
        --------
        dict
            Dictionary of DataFrames for portfolio stocks
        """
        if portfolio_name in self.TSX_STOCKS:
            symbols = self.TSX_STOCKS[portfolio_name]
            return self.fetch_multiple_stocks(symbols, period=period)
        else:
            logger.error(f"Portfolio '{portfolio_name}' not found")
            return {}
    
    def get_returns(self, data, log_returns=True):
        """
        Calculate returns from price data
        
        Parameters:
        -----------
        data : pd.DataFrame or dict
            Price data or dictionary of DataFrames
        log_returns : bool
            If True, calculate log returns; else simple returns
            
        Returns:
        --------
        pd.DataFrame or dict
            Returns data
        """
        if isinstance(data, dict):
            returns_dict = {}
            for symbol, df in data.items():
                returns_dict[symbol] = self._calculate_returns(df, log_returns)
            return returns_dict
        else:
            return self._calculate_returns(data, log_returns)
    
    @staticmethod
    def _calculate_returns(data, log_returns=True):
        """Calculate returns from price series"""
        if log_returns:
            return np.log(data['Close'] / data['Close'].shift(1)).dropna()
        else:
            return data['Close'].pct_change().dropna()
    
    def get_summary_stats(self, returns):
        """
        Calculate summary statistics for returns
        
        Parameters:
        -----------
        returns : pd.Series or dict
            Returns data
            
        Returns:
        --------
        pd.DataFrame
            Summary statistics
        """
        if isinstance(returns, dict):
            stats = {}
            for symbol, ret in returns.items():
                stats[symbol] = self._calculate_stats(ret)
            return pd.DataFrame(stats)
        else:
            return self._calculate_stats(returns)
    
    @staticmethod
    def _calculate_stats(returns):
        """Calculate individual return statistics"""
        return {
            'Mean': returns.mean(),
            'Std Dev': returns.std(),
            'Min': returns.min(),
            'Max': returns.max(),
            'Skewness': returns.skew(),
            'Kurtosis': returns.kurtosis(),
            'Annual Return': returns.mean() * 252,
            'Annual Volatility': returns.std() * np.sqrt(252),
        }
    
    def get_correlation_matrix(self, returns_dict):
        """
        Calculate correlation matrix for multiple stocks
        
        Parameters:
        -----------
        returns_dict : dict
            Dictionary of return series {symbol: Series}
            
        Returns:
        --------
        pd.DataFrame
            Correlation matrix
        """
        returns_df = pd.concat(returns_dict.values(), axis=1)
        returns_df.columns = returns_dict.keys()
        return returns_df.corr()
    
    def get_covariance_matrix(self, returns_dict, annualized=True):
        """
        Calculate covariance matrix
        
        Parameters:
        -----------
        returns_dict : dict
            Dictionary of return series
        annualized : bool
            If True, annualize the covariance
            
        Returns:
        --------
        pd.DataFrame
            Covariance matrix
        """
        returns_df = pd.concat(returns_dict.values(), axis=1)
        returns_df.columns = returns_dict.keys()
        cov_matrix = returns_df.cov()
        
        if annualized:
            cov_matrix = cov_matrix * 252
        
        return cov_matrix
    
    def save_data(self, data, filepath):
        """Save data to CSV"""
        try:
            if isinstance(data, dict):
                for symbol, df in data.items():
                    df.to_csv(f"{filepath}_{symbol}.csv")
            else:
                data.to_csv(filepath)
            logger.info(f"Data saved to {filepath}")
        except Exception as e:
            logger.error(f"Error saving data: {str(e)}")
    
    def load_data(self, filepath):
        """Load data from CSV"""
        try:
            data = pd.read_csv(filepath, index_col=0, parse_dates=True)
            logger.info(f"Data loaded from {filepath}")
            return data
        except Exception as e:
            logger.error(f"Error loading data: {str(e)}")
            return None


def fetch_tsx_data(symbols, period='5y', interval='1d'):
    """
    Convenience function to fetch TSX data
    
    Parameters:
    -----------
    symbols : str or list
        Stock symbol(s)
    period : str
        Historical period
    interval : str
        Data interval
        
    Returns:
    --------
    pd.DataFrame or dict
        Price data
    """
    fetcher = TSXDataFetcher(period=period, interval=interval)
    
    if isinstance(symbols, str):
        return fetcher.fetch_stock_data(symbols)
    else:
        return fetcher.fetch_multiple_stocks(symbols)


if __name__ == "__main__":
    # Example usage
    fetcher = TSXDataFetcher(period='2y')
    
    # Fetch single stock
    ry_data = fetcher.fetch_stock_data('RY.TO')
    print(f"\nRoyal Bank data shape: {ry_data.shape}")
    print(ry_data.head())
    
    # Fetch multiple stocks
    symbols = ['RY.TO', 'TD.TO', 'BNS.TO']
    multi_data = fetcher.fetch_multiple_stocks(symbols)
    print(f"\nFetched {len(multi_data)} stocks")
    
    # Calculate returns
    returns = fetcher.get_returns(multi_data)
    stats = fetcher.get_summary_stats(returns)
    print("\nReturn Statistics:")
    print(stats)
    
    # Correlation
    corr = fetcher.get_correlation_matrix(returns)
    print("\nCorrelation Matrix:")
    print(corr)
