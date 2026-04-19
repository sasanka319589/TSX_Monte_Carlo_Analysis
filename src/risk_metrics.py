"""
Risk Analysis Module
Calculates financial risk metrics: VaR, ES, Sharpe Ratio, etc.
"""

import numpy as np
import pandas as pd
from scipy import stats
import logging

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)


class RiskAnalyzer:
    """Calculates financial risk metrics"""
    
    def __init__(self, returns_data, risk_free_rate=0.03):
        """
        Initialize risk analyzer
        
        Parameters:
        -----------
        returns_data : pd.Series or dict
            Return data (daily returns)
        risk_free_rate : float
            Annual risk-free rate (default 3%)
        """
        self.returns_data = returns_data
        self.risk_free_rate = risk_free_rate
    
    def value_at_risk(self, confidence=0.95, method='percentile'):
        """
        Calculate Value at Risk (VaR)
        
        Parameters:
        -----------
        confidence : float
            Confidence level (e.g., 0.95 for 95%)
        method : str
            Calculation method ('percentile', 'normal', 'historical')
            
        Returns:
        --------
        dict
            VaR values for each asset
        """
        if isinstance(self.returns_data, dict):
            var_dict = {}
            for symbol, returns in self.returns_data.items():
                var_dict[symbol] = self._calculate_var(returns, confidence, method)
            return var_dict
        else:
            return self._calculate_var(self.returns_data, confidence, method)
    
    def _calculate_var(self, returns, confidence=0.95, method='percentile'):
        """Calculate VaR for single return series"""
        alpha = 1 - confidence
        
        if method == 'percentile':
            return np.percentile(returns, alpha * 100)
        elif method == 'normal':
            return stats.norm.ppf(alpha) * returns.std() + returns.mean()
        elif method == 'historical':
            return np.quantile(returns, alpha)
        else:
            raise ValueError(f"Unknown method: {method}")
    
    def expected_shortfall(self, confidence=0.95):
        """
        Calculate Expected Shortfall (ES) / Conditional VaR
        
        Parameters:
        -----------
        confidence : float
            Confidence level
            
        Returns:
        --------
        dict or float
            Expected Shortfall for each asset
        """
        if isinstance(self.returns_data, dict):
            es_dict = {}
            for symbol, returns in self.returns_data.items():
                es_dict[symbol] = self._calculate_es(returns, confidence)
            return es_dict
        else:
            return self._calculate_es(self.returns_data, confidence)
    
    def _calculate_es(self, returns, confidence=0.95):
        """Calculate ES for single return series"""
        alpha = 1 - confidence
        var = self._calculate_var(returns, confidence)
        return returns[returns <= var].mean()
    
    def sharpe_ratio(self, annual=True):
        """
        Calculate Sharpe Ratio
        
        Risk-adjusted return measure: (Portfolio Return - Risk-Free Rate) / Volatility
        
        Parameters:
        -----------
        annual : bool
            If True, annualize the ratio
            
        Returns:
        --------
        dict or float
            Sharpe ratio for each asset
        """
        if isinstance(self.returns_data, dict):
            sharpe_dict = {}
            for symbol, returns in self.returns_data.items():
                sharpe_dict[symbol] = self._calculate_sharpe(returns, annual)
            return sharpe_dict
        else:
            return self._calculate_sharpe(self.returns_data, annual)
    
    def _calculate_sharpe(self, returns, annual=True):
        """Calculate Sharpe ratio for single return series"""
        excess_return = returns.mean() - self.risk_free_rate / 252
        volatility = returns.std()
        
        if annual:
            excess_return *= 252
            volatility *= np.sqrt(252)
        
        return excess_return / volatility if volatility != 0 else 0
    
    def sortino_ratio(self, target_return=0, annual=True):
        """
        Calculate Sortino Ratio
        
        Like Sharpe but only penalizes downside volatility
        
        Parameters:
        -----------
        target_return : float
            Target return threshold
        annual : bool
            If True, annualize
            
        Returns:
        --------
        dict or float
            Sortino ratio
        """
        if isinstance(self.returns_data, dict):
            sortino_dict = {}
            for symbol, returns in self.returns_data.items():
                sortino_dict[symbol] = self._calculate_sortino(returns, target_return, annual)
            return sortino_dict
        else:
            return self._calculate_sortino(self.returns_data, target_return, annual)
    
    def _calculate_sortino(self, returns, target_return=0, annual=True):
        """Calculate Sortino ratio"""
        excess_return = returns.mean() - target_return / 252
        downside = returns[returns < target_return / 252].std()
        
        if annual:
            excess_return *= 252
            downside *= np.sqrt(252)
        
        return excess_return / downside if downside != 0 else 0
    
    def maximum_drawdown(self, window=252):
        """
        Calculate Maximum Drawdown
        
        Largest peak-to-trough decline
        
        Parameters:
        -----------
        window : int
            Rolling window (default 252 days = 1 year)
            
        Returns:
        --------
        dict or float
            Maximum drawdown for each asset
        """
        if isinstance(self.returns_data, dict):
            mdd_dict = {}
            for symbol, returns in self.returns_data.items():
                mdd_dict[symbol] = self._calculate_mdd(returns, window)
            return mdd_dict
        else:
            return self._calculate_mdd(self.returns_data, window)
    
    def _calculate_mdd(self, returns, window=252):
        """Calculate maximum drawdown"""
        cumulative = (1 + returns).cumprod()
        running_max = cumulative.expanding().max()
        drawdown = (cumulative - running_max) / running_max
        return drawdown.min()
    
    def calmar_ratio(self):
        """
        Calculate Calmar Ratio
        
        Annual return / Maximum Drawdown
        
        Returns:
        --------
        dict or float
            Calmar ratio
        """
        if isinstance(self.returns_data, dict):
            calmar_dict = {}
            for symbol, returns in self.returns_data.items():
                calmar_dict[symbol] = self._calculate_calmar(returns)
            return calmar_dict
        else:
            return self._calculate_calmar(self.returns_data)
    
    def _calculate_calmar(self, returns):
        """Calculate Calmar ratio"""
        annual_return = returns.mean() * 252
        mdd = self._calculate_mdd(returns)
        return annual_return / abs(mdd) if mdd != 0 else 0
    
    def get_risk_summary(self, confidence=0.95):
        """
        Get comprehensive risk summary
        
        Parameters:
        -----------
        confidence : float
            Confidence level for VaR/ES
            
        Returns:
        --------
        pd.DataFrame
            Summary of risk metrics
        """
        if isinstance(self.returns_data, dict):
            summary_dict = {}
            for symbol, returns in self.returns_data.items():
                summary_dict[symbol] = self._get_summary(returns, confidence)
            return pd.DataFrame(summary_dict)
        else:
            summary = self._get_summary(self.returns_data, confidence)
            return pd.Series(summary)
    
    def _get_summary(self, returns, confidence=0.95):
        """Get risk summary for single asset"""
        return {
            'Mean Return': returns.mean() * 252,
            'Volatility': returns.std() * np.sqrt(252),
            'Skewness': returns.skew(),
            'Kurtosis': returns.kurtosis(),
            f'VaR ({confidence:.0%})': self._calculate_var(returns, confidence),
            f'ES ({confidence:.0%})': self._calculate_es(returns, confidence),
            'Sharpe Ratio': self._calculate_sharpe(returns, annual=True),
            'Sortino Ratio': self._calculate_sortino(returns, annual=True),
            'Max Drawdown': self._calculate_mdd(returns),
            'Calmar Ratio': self._calculate_calmar(returns),
        }


class PortfolioRiskAnalyzer:
    """Analyze portfolio-level risk metrics"""
    
    def __init__(self, portfolio_returns, portfolio_values=None):
        """
        Initialize portfolio risk analyzer
        
        Parameters:
        -----------
        portfolio_returns : pd.Series
            Portfolio returns
        portfolio_values : pd.Series, optional
            Portfolio values over time
        """
        self.portfolio_returns = portfolio_returns
        self.portfolio_values = portfolio_values
    
    def portfolio_var(self, confidence=0.95):
        """Portfolio Value at Risk"""
        analyzer = RiskAnalyzer(self.portfolio_returns)
        return analyzer.value_at_risk(confidence)
    
    def portfolio_es(self, confidence=0.95):
        """Portfolio Expected Shortfall"""
        analyzer = RiskAnalyzer(self.portfolio_returns)
        return analyzer.expected_shortfall(confidence)
    
    def portfolio_sharpe(self):
        """Portfolio Sharpe Ratio"""
        analyzer = RiskAnalyzer(self.portfolio_returns)
        return analyzer.sharpe_ratio(annual=True)
    
    def portfolio_stats(self, confidence=0.95):
        """Get all portfolio statistics"""
        analyzer = RiskAnalyzer(self.portfolio_returns)
        return analyzer.get_risk_summary(confidence)


if __name__ == "__main__":
    from data_fetcher import TSXDataFetcher
    
    # Fetch data and calculate returns
    fetcher = TSXDataFetcher(period='3y')
    data = fetcher.fetch_multiple_stocks(['RY.TO', 'TD.TO', 'BNS.TO'])
    returns = fetcher.get_returns(data)
    
    # Analyze risk
    analyzer = RiskAnalyzer(returns)
    
    print("Value at Risk (95%):")
    print(analyzer.value_at_risk(0.95))
    
    print("\nExpected Shortfall (95%):")
    print(analyzer.expected_shortfall(0.95))
    
    print("\nSharpe Ratios:")
    print(analyzer.sharpe_ratio())
    
    print("\nRisk Summary:")
    print(analyzer.get_risk_summary())
