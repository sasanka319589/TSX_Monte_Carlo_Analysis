"""
Visualization Module
Creates plots for Monte Carlo results and risk analysis
"""

import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from matplotlib.patches import Patch
import logging

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

# Set style
sns.set_style("whitegrid")
plt.rcParams['figure.figsize'] = (12, 8)
plt.rcParams['font.size'] = 10


class MonteCarloVisualizer:
    """Create visualizations for Monte Carlo simulations"""
    
    def __init__(self, figsize=(12, 8), dpi=100, style='seaborn'):
        """Initialize visualizer"""
        self.figsize = figsize
        self.dpi = dpi
        sns.set_style(style)
    
    def plot_price_paths(self, paths, initial_price, num_to_plot=100, percentiles=[5, 50, 95]):
        """
        Plot Monte Carlo price paths
        
        Parameters:
        -----------
        paths : np.array
            (num_simulations, days+1) price paths
        initial_price : float
            Initial stock price
        num_to_plot : int
            Number of individual paths to plot
        percentiles : list
            Percentiles to highlight
            
        Returns:
        --------
        fig, ax : matplotlib objects
        """
        fig, ax = plt.subplots(figsize=self.figsize, dpi=self.dpi)
        
        days = paths.shape[1]
        time = np.arange(days)
        
        # Plot subset of paths
        indices = np.random.choice(paths.shape[0], min(num_to_plot, paths.shape[0]), replace=False)
        for idx in indices:
            ax.plot(time, paths[idx, :], alpha=0.05, color='blue')
        
        # Plot percentiles
        colors = ['red', 'green', 'orange']
        for perc, color in zip(percentiles, colors):
            percentile_path = np.percentile(paths, perc, axis=0)
            ax.plot(time, percentile_path, color=color, linewidth=2, label=f'{perc}th percentile')
        
        # Plot initial price
        ax.axhline(y=initial_price, color='black', linestyle='--', linewidth=2, label='Initial Price')
        
        ax.set_xlabel('Days', fontsize=12)
        ax.set_ylabel('Stock Price ($)', fontsize=12)
        ax.set_title('Monte Carlo Price Path Simulation', fontsize=14, fontweight='bold')
        ax.legend(loc='best', fontsize=10)
        ax.grid(True, alpha=0.3)
        
        return fig, ax
    
    def plot_final_price_distribution(self, final_prices, initial_price, bins=50):
        """
        Plot distribution of final prices
        
        Parameters:
        -----------
        final_prices : np.array
            Final prices from all simulations
        initial_price : float
            Initial stock price
        bins : int
            Number of histogram bins
            
        Returns:
        --------
        fig, ax : matplotlib objects
        """
        fig, ax = plt.subplots(figsize=self.figsize, dpi=self.dpi)
        
        # Plot histogram
        counts, edges, patches = ax.hist(final_prices, bins=bins, alpha=0.7, color='steelblue', edgecolor='black')
        
        # Highlight VaR region (bottom 5%)
        var_95 = np.percentile(final_prices, 5)
        for i, patch in enumerate(patches):
            if edges[i] <= var_95:
                patch.set_facecolor('red')
                patch.set_alpha(0.7)
        
        # Add vertical lines for key values
        ax.axvline(initial_price, color='black', linestyle='--', linewidth=2, label=f'Initial: ${initial_price:.2f}')
        ax.axvline(np.mean(final_prices), color='green', linestyle='--', linewidth=2, label=f'Mean: ${np.mean(final_prices):.2f}')
        ax.axvline(np.median(final_prices), color='blue', linestyle='--', linewidth=2, label=f'Median: ${np.median(final_prices):.2f}')
        ax.axvline(var_95, color='red', linestyle='--', linewidth=2, label=f'VaR(95%): ${var_95:.2f}')
        
        ax.set_xlabel('Final Stock Price ($)', fontsize=12)
        ax.set_ylabel('Frequency', fontsize=12)
        ax.set_title('Distribution of Final Stock Prices (Monte Carlo)', fontsize=14, fontweight='bold')
        ax.legend(loc='best', fontsize=10)
        ax.grid(True, alpha=0.3, axis='y')
        
        return fig, ax
    
    def plot_returns_distribution(self, final_prices, initial_price, bins=50):
        """Plot distribution of returns"""
        returns = (final_prices - initial_price) / initial_price * 100
        
        fig, ax = plt.subplots(figsize=self.figsize, dpi=self.dpi)
        
        ax.hist(returns, bins=bins, alpha=0.7, color='steelblue', edgecolor='black')
        ax.axvline(np.mean(returns), color='green', linestyle='--', linewidth=2, label=f'Mean: {np.mean(returns):.2f}%')
        ax.axvline(np.median(returns), color='blue', linestyle='--', linewidth=2, label=f'Median: {np.median(returns):.2f}%')
        ax.axvline(0, color='black', linestyle='-', linewidth=1, alpha=0.5)
        
        ax.set_xlabel('Return (%)', fontsize=12)
        ax.set_ylabel('Frequency', fontsize=12)
        ax.set_title('Distribution of Returns (Monte Carlo)', fontsize=14, fontweight='bold')
        ax.legend(loc='best', fontsize=10)
        ax.grid(True, alpha=0.3, axis='y')
        
        return fig, ax
    
    def plot_confidence_interval(self, final_prices, initial_price, confidence=0.95):
        """Plot confidence intervals"""
        alpha = (1 - confidence) / 2
        lower = np.percentile(final_prices, alpha * 100)
        upper = np.percentile(final_prices, (1 - alpha) * 100)
        mean = np.mean(final_prices)
        
        fig, ax = plt.subplots(figsize=(10, 6), dpi=self.dpi)
        
        # Create a simple visualization
        y_pos = 0
        ax.barh([y_pos], [upper - lower], left=[lower], height=0.3, color='steelblue', alpha=0.7, label='Confidence Interval')
        ax.scatter([lower], [y_pos], color='red', s=100, marker='|', linewidths=3, label='Lower Bound')
        ax.scatter([upper], [y_pos], color='red', s=100, marker='|', linewidths=3, label='Upper Bound')
        ax.scatter([mean], [y_pos], color='green', s=100, marker='o', label='Mean')
        ax.scatter([initial_price], [y_pos], color='black', s=100, marker='s', label='Initial Price')
        
        ax.set_xlim(lower * 0.9, upper * 1.1)
        ax.set_ylim(-0.5, 0.5)
        ax.set_xlabel('Stock Price ($)', fontsize=12)
        ax.set_title(f'{confidence:.0%} Confidence Interval for Final Price', fontsize=14, fontweight='bold')
        ax.legend(loc='upper left', fontsize=10)
        ax.set_yticks([])
        ax.grid(True, alpha=0.3, axis='x')
        
        # Add annotations
        ax.text(lower, y_pos - 0.15, f'${lower:.2f}', ha='center', fontsize=10)
        ax.text(upper, y_pos - 0.15, f'${upper:.2f}', ha='center', fontsize=10)
        ax.text(mean, y_pos + 0.15, f'${mean:.2f}', ha='center', fontsize=10)
        
        return fig, ax
    
    def plot_cumulative_returns(self, paths, initial_price):
        """Plot cumulative returns over time"""
        returns = (paths - paths[:, 0:1]) / paths[:, 0:1] * 100
        mean_returns = np.mean(returns, axis=0)
        percentile_5 = np.percentile(returns, 5, axis=0)
        percentile_95 = np.percentile(returns, 95, axis=0)
        
        fig, ax = plt.subplots(figsize=self.figsize, dpi=self.dpi)
        
        days = np.arange(paths.shape[1])
        
        # Plot percentile bands
        ax.fill_between(days, percentile_5, percentile_95, alpha=0.2, color='blue', label='5th-95th Percentile')
        ax.plot(days, mean_returns, color='green', linewidth=2, label='Mean')
        ax.plot(days, percentile_5, color='red', linestyle='--', linewidth=1, label='5th Percentile')
        ax.plot(days, percentile_95, color='orange', linestyle='--', linewidth=1, label='95th Percentile')
        
        ax.axhline(y=0, color='black', linestyle='-', linewidth=0.5, alpha=0.5)
        ax.set_xlabel('Days', fontsize=12)
        ax.set_ylabel('Cumulative Return (%)', fontsize=12)
        ax.set_title('Cumulative Returns Over Time (Monte Carlo)', fontsize=14, fontweight='bold')
        ax.legend(loc='best', fontsize=10)
        ax.grid(True, alpha=0.3)
        
        return fig, ax
    
    def plot_risk_metrics(self, metrics_dict):
        """Plot risk metrics comparison"""
        fig, axes = plt.subplots(2, 2, figsize=(14, 10), dpi=self.dpi)
        
        symbols = list(metrics_dict.keys())
        
        # VaR
        var_values = [metrics_dict[s].get('VaR (0.95)', 0) for s in symbols]
        axes[0, 0].bar(symbols, var_values, color='red', alpha=0.7)
        axes[0, 0].set_ylabel('Value at Risk', fontsize=11)
        axes[0, 0].set_title('Value at Risk (95%)', fontsize=12, fontweight='bold')
        axes[0, 0].grid(True, alpha=0.3, axis='y')
        
        # Sharpe Ratio
        sharpe_values = [metrics_dict[s].get('Sharpe Ratio', 0) for s in symbols]
        axes[0, 1].bar(symbols, sharpe_values, color='green', alpha=0.7)
        axes[0, 1].set_ylabel('Sharpe Ratio', fontsize=11)
        axes[0, 1].set_title('Sharpe Ratio', fontsize=12, fontweight='bold')
        axes[0, 1].grid(True, alpha=0.3, axis='y')
        
        # Volatility
        vol_values = [metrics_dict[s].get('Volatility', 0) for s in symbols]
        axes[1, 0].bar(symbols, vol_values, color='orange', alpha=0.7)
        axes[1, 0].set_ylabel('Annual Volatility', fontsize=11)
        axes[1, 0].set_title('Annual Volatility', fontsize=12, fontweight='bold')
        axes[1, 0].grid(True, alpha=0.3, axis='y')
        
        # Max Drawdown
        mdd_values = [metrics_dict[s].get('Max Drawdown', 0) for s in symbols]
        axes[1, 1].bar(symbols, mdd_values, color='purple', alpha=0.7)
        axes[1, 1].set_ylabel('Maximum Drawdown', fontsize=11)
        axes[1, 1].set_title('Maximum Drawdown', fontsize=12, fontweight='bold')
        axes[1, 1].grid(True, alpha=0.3, axis='y')
        
        plt.tight_layout()
        return fig, axes
    
    def plot_correlation_heatmap(self, correlation_matrix):
        """Plot correlation heatmap"""
        fig, ax = plt.subplots(figsize=(10, 8), dpi=self.dpi)
        
        sns.heatmap(correlation_matrix, annot=True, fmt='.2f', cmap='coolwarm', 
                   center=0, vmin=-1, vmax=1, square=True, ax=ax,
                   cbar_kws={'label': 'Correlation'})
        
        ax.set_title('Asset Correlation Matrix', fontsize=14, fontweight='bold')
        
        return fig, ax


def save_figure(fig, filepath):
    """Save figure to file"""
    try:
        fig.savefig(filepath, dpi=300, bbox_inches='tight')
        logger.info(f"Figure saved to {filepath}")
    except Exception as e:
        logger.error(f"Error saving figure: {str(e)}")


if __name__ == "__main__":
    from monte_carlo import MonteCarloSimulator
    from data_fetcher import TSXDataFetcher
    
    # Fetch data and run simulation
    fetcher = TSXDataFetcher(period='3y')
    data = fetcher.fetch_stock_data('RY.TO')
    
    simulator = MonteCarloSimulator(data, num_simulations=10000)
    results = simulator.simulate(days=252)
    
    # Create visualizations
    viz = MonteCarloVisualizer()
    
    # Price paths
    fig1, ax1 = viz.plot_price_paths(results['paths'], data['Close'].iloc[-1])
    plt.show()
    
    # Final price distribution
    fig2, ax2 = viz.plot_final_price_distribution(results['final_prices'], data['Close'].iloc[-1])
    plt.show()
    
    # Returns distribution
    fig3, ax3 = viz.plot_returns_distribution(results['final_prices'], data['Close'].iloc[-1])
    plt.show()
