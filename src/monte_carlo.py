"""
Monte Carlo Simulation Engine
Implements Geometric Brownian Motion for stock price simulation
"""

import numpy as np
import pandas as pd
from scipy import stats
import logging

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)


class MonteCarloSimulator:
    """Monte Carlo simulator using Geometric Brownian Motion"""
    
    def __init__(self, price_data, num_simulations=10000, random_seed=42):
        """
        Initialize Monte Carlo simulator
        
        Parameters:
        -----------
        price_data : pd.Series or pd.DataFrame
            Historical price data (Close prices)
        num_simulations : int
            Number of simulation paths
        random_seed : int
            Random seed for reproducibility
        """
        self.num_simulations = num_simulations
        self.random_seed = random_seed
        np.random.seed(random_seed)
        
        # Handle both single series and DataFrame
        if isinstance(price_data, pd.DataFrame):
            self.prices = price_data['Close']
        else:
            self.prices = price_data
        
        self.initial_price = self.prices.iloc[-1]
        self.returns = np.log(self.prices / self.prices.shift(1)).dropna()
        
        # Calculate GBM parameters
        self.mu = self.returns.mean()  # Drift
        self.sigma = self.returns.std()  # Volatility
        self.annual_mu = self.mu * 252  # Annualized drift
        self.annual_sigma = self.sigma * np.sqrt(252)  # Annualized volatility
        
        logger.info(f"Simulator initialized:")
        logger.info(f"  Initial Price: ${self.initial_price:.2f}")
        logger.info(f"  Daily Drift (μ): {self.mu:.6f}")
        logger.info(f"  Daily Volatility (σ): {self.sigma:.6f}")
        logger.info(f"  Annual Drift: {self.annual_mu:.2%}")
        logger.info(f"  Annual Volatility: {self.annual_sigma:.2%}")
    
    def simulate(self, days=252, dt=1/252):
        """
        Run Monte Carlo simulation
        
        Parameters:
        -----------
        days : int
            Number of days to simulate
        dt : float
            Time step (1/252 for daily)
            
        Returns:
        --------
        dict
            Simulation results with keys:
            - 'paths': (num_simulations, days+1) array of price paths
            - 'final_prices': Final prices from each simulation
            - 'summary': Summary statistics
        """
        logger.info(f"Running {self.num_simulations} simulations for {days} days...")
        
        # Initialize price paths
        paths = np.zeros((self.num_simulations, days + 1))
        paths[:, 0] = self.initial_price
        
        # Generate random increments
        z = np.random.standard_normal((self.num_simulations, days))
        
        # Generate price paths using GBM
        for t in range(1, days + 1):
            paths[:, t] = paths[:, t-1] * np.exp(
                (self.mu - 0.5 * self.sigma**2) * dt + self.sigma * np.sqrt(dt) * z[:, t-1]
            )
        
        self.simulation_results = {
            'paths': paths,
            'final_prices': paths[:, -1],
            'days': days,
            'dt': dt
        }
        
        logger.info(f"Simulation complete")
        return self.simulation_results
    
    def get_price_paths(self):
        """Get simulated price paths"""
        if 'paths' not in self.simulation_results:
            raise ValueError("Must run simulate() first")
        return self.simulation_results['paths']
    
    def get_summary_statistics(self):
        """
        Calculate summary statistics of simulation results
        
        Returns:
        --------
        dict
            Summary statistics
        """
        if 'final_prices' not in self.simulation_results:
            raise ValueError("Must run simulate() first")
        
        final_prices = self.simulation_results['final_prices']
        
        stats_dict = {
            'Initial Price': self.initial_price,
            'Mean Final Price': np.mean(final_prices),
            'Median Final Price': np.median(final_prices),
            'Std Dev Final Price': np.std(final_prices),
            'Min Final Price': np.min(final_prices),
            'Max Final Price': np.max(final_prices),
            'Expected Return': (np.mean(final_prices) - self.initial_price) / self.initial_price,
        }
        
        return stats_dict
    
    def get_percentiles(self, percentiles=[5, 25, 50, 75, 95]):
        """
        Get percentiles of final prices
        
        Parameters:
        -----------
        percentiles : list
            List of percentiles (0-100)
            
        Returns:
        --------
        dict
            Percentile values
        """
        if 'final_prices' not in self.simulation_results:
            raise ValueError("Must run simulate() first")
        
        final_prices = self.simulation_results['final_prices']
        result = {}
        for p in percentiles:
            result[f'P{p}'] = np.percentile(final_prices, p)
        
        return result
    
    def get_confidence_interval(self, confidence=0.95):
        """
        Get confidence interval for final price
        
        Parameters:
        -----------
        confidence : float
            Confidence level (0-1)
            
        Returns:
        --------
        tuple
            (lower_bound, upper_bound)
        """
        if 'final_prices' not in self.simulation_results:
            raise ValueError("Must run simulate() first")
        
        final_prices = self.simulation_results['final_prices']
        alpha = (1 - confidence) / 2
        
        lower = np.percentile(final_prices, alpha * 100)
        upper = np.percentile(final_prices, (1 - alpha) * 100)
        
        return lower, upper
    
    def get_probability_above(self, target_price):
        """
        Get probability of price exceeding target
        
        Parameters:
        -----------
        target_price : float
            Target price level
            
        Returns:
        --------
        float
            Probability (0-1)
        """
        if 'final_prices' not in self.simulation_results:
            raise ValueError("Must run simulate() first")
        
        final_prices = self.simulation_results['final_prices']
        return np.sum(final_prices > target_price) / len(final_prices)
    
    def get_probability_below(self, target_price):
        """Get probability of price falling below target"""
        return 1 - self.get_probability_above(target_price)
    
    def reset(self):
        """Reset simulation results"""
        self.simulation_results = {}
        logger.info("Simulation results cleared")


class PortfolioMonteCarloSimulator:
    """Monte Carlo simulator for portfolios of multiple stocks"""
    
    def __init__(self, returns_data, weights=None, num_simulations=10000, random_seed=42):
        """
        Initialize portfolio simulator
        
        Parameters:
        -----------
        returns_data : dict or pd.DataFrame
            Dictionary of return series or DataFrame with returns
        weights : dict or array-like
            Portfolio weights
        num_simulations : int
            Number of simulation paths
        random_seed : int
            Random seed for reproducibility
        """
        self.num_simulations = num_simulations
        self.random_seed = random_seed
        np.random.seed(random_seed)
        
        # Convert to DataFrame if needed
        if isinstance(returns_data, dict):
            self.returns_df = pd.concat(returns_data.values(), axis=1)
            self.returns_df.columns = returns_data.keys()
            self.symbols = list(returns_data.keys())
        else:
            self.returns_df = returns_data
            self.symbols = returns_data.columns.tolist()
        
        # Set weights
        n_assets = len(self.symbols)
        if weights is None:
            self.weights = np.array([1/n_assets] * n_assets)
        else:
            if isinstance(weights, dict):
                self.weights = np.array([weights[s] for s in self.symbols])
            else:
                self.weights = np.array(weights)
        
        # Ensure weights sum to 1
        self.weights = self.weights / self.weights.sum()
        
        # Calculate portfolio statistics
        self.mean_returns = self.returns_df.mean()
        self.cov_matrix = self.returns_df.cov()
        self.portfolio_mean = np.sum(self.mean_returns * self.weights) * 252
        self.portfolio_std = np.sqrt(np.dot(self.weights, np.dot(self.cov_matrix * 252, self.weights)))
        
        logger.info(f"Portfolio simulator initialized:")
        logger.info(f"  Assets: {self.symbols}")
        logger.info(f"  Weights: {dict(zip(self.symbols, self.weights))}")
        logger.info(f"  Annual Return: {self.portfolio_mean:.2%}")
        logger.info(f"  Annual Volatility: {self.portfolio_std:.2%}")
    
    def simulate(self, days=252):
        """
        Simulate portfolio values
        
        Parameters:
        -----------
        days : int
            Number of days to simulate
            
        Returns:
        --------
        dict
            Simulation results
        """
        logger.info(f"Running {self.num_simulations} portfolio simulations for {days} days...")
        
        # Daily portfolio return parameters
        daily_mean = self.portfolio_mean / 252
        daily_std = self.portfolio_std / np.sqrt(252)
        
        # Initialize portfolio values
        portfolio_values = np.zeros((self.num_simulations, days + 1))
        portfolio_values[:, 0] = 1.0  # Normalized to 1
        
        # Generate correlated random increments
        z = np.random.multivariate_normal(
            np.zeros(len(self.symbols)),
            self.cov_matrix,
            size=(self.num_simulations, days)
        )
        
        # Generate portfolio paths
        for t in range(1, days + 1):
            portfolio_returns = np.dot(z[:, t-1, :], self.weights)
            portfolio_values[:, t] = portfolio_values[:, t-1] * (1 + portfolio_returns)
        
        self.simulation_results = {
            'values': portfolio_values,
            'final_values': portfolio_values[:, -1],
            'days': days
        }
        
        logger.info(f"Portfolio simulation complete")
        return self.simulation_results
    
    def get_summary_statistics(self):
        """Get summary statistics"""
        if 'final_values' not in self.simulation_results:
            raise ValueError("Must run simulate() first")
        
        final_values = self.simulation_results['final_values']
        
        return {
            'Initial Value': 1.0,
            'Mean Final Value': np.mean(final_values),
            'Median Final Value': np.median(final_values),
            'Std Dev': np.std(final_values),
            'Min Value': np.min(final_values),
            'Max Value': np.max(final_values),
            'Mean Return': np.mean(final_values) - 1.0,
        }


if __name__ == "__main__":
    # Example: Load data and run simulation
    from data_fetcher import TSXDataFetcher
    
    # Fetch data
    fetcher = TSXDataFetcher(period='3y')
    ry_data = fetcher.fetch_stock_data('RY.TO')
    
    # Run simulation
    simulator = MonteCarloSimulator(ry_data, num_simulations=10000)
    results = simulator.simulate(days=252)
    
    # Get results
    stats = simulator.get_summary_statistics()
    print("Summary Statistics:")
    for key, value in stats.items():
        print(f"  {key}: {value:.4f}")
    
    # Percentiles
    percentiles = simulator.get_percentiles()
    print("\nPrice Percentiles:")
    for p, value in percentiles.items():
        print(f"  {p}: ${value:.2f}")
    
    # Confidence interval
    ci_lower, ci_upper = simulator.get_confidence_interval(0.95)
    print(f"\n95% Confidence Interval: [${ci_lower:.2f}, ${ci_upper:.2f}]")
