"""
TSX Monte Carlo Analysis Package

A comprehensive Python package for Monte Carlo simulation and analysis
of Toronto Stock Exchange stocks.
"""

__version__ = "1.0.0"
__author__ = "Sasanka Srikakolapu"
__email__ = "sasanka.srikakolapu@gmail.com"

from .data_fetcher import TSXDataFetcher, fetch_tsx_data
from .monte_carlo import MonteCarloSimulator, PortfolioMonteCarloSimulator
from .risk_metrics import RiskAnalyzer, PortfolioRiskAnalyzer
from .visualization import MonteCarloVisualizer

__all__ = [
    'TSXDataFetcher',
    'fetch_tsx_data',
    'MonteCarloSimulator',
    'PortfolioMonteCarloSimulator',
    'RiskAnalyzer',
    'PortfolioRiskAnalyzer',
    'MonteCarloVisualizer',
]
