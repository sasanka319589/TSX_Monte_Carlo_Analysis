# Monte Carlo Analysis for Toronto Stock Exchange (TSX)

A comprehensive Python project for performing Monte Carlo simulations and financial analysis on Toronto Stock Exchange stocks using real market data and advanced statistical methods.

## 📊 Project Overview

This project provides tools and Jupyter notebooks for:
- **Data Collection**: Real-time TSX stock data using yfinance
- **Monte Carlo Simulations**: Price path simulations using Geometric Brownian Motion (GBM)
- **Risk Analysis**: Value at Risk (VaR), Expected Shortfall (ES), and stress testing
- **Portfolio Analysis**: Multi-stock correlation and diversification effects
- **Forecasting**: Price predictions with confidence intervals
- **Visualization**: Professional plots and interactive dashboards

## 🎯 Features

✅ **Real Market Data** - Fetch live TSX data via yfinance
✅ **GBM Model** - Geometric Brownian Motion for realistic stock dynamics
✅ **Monte Carlo Engine** - Configurable multi-path simulations
✅ **Risk Metrics** - VaR, CVaR, Sharpe ratio, maximum drawdown
✅ **Portfolio Analysis** - Correlation matrices, efficient frontier
✅ **Visualization** - Price paths, distribution plots, heatmaps
✅ **Backtesting** - Validate model predictions against historical data
✅ **Interactive Notebooks** - Step-by-step learning and analysis

## 📁 Project Structure

```
TSX-Monte-Carlo-Analysis/
├── notebooks/
│   ├── 01_Data_Collection_TSX.ipynb          # Fetch and explore TSX data
│   ├── 02_Descriptive_Statistics.ipynb       # Statistical analysis
│   ├── 03_Monte_Carlo_Basics.ipynb           # Introduction to MC simulation
│   ├── 04_GBM_Model_Theory.ipynb             # Geometric Brownian Motion explained
│   ├── 05_Single_Stock_Simulation.ipynb      # Simulate individual stocks
│   ├── 06_Risk_Analysis_VaR_ES.ipynb         # Risk metrics calculation
│   ├── 07_Portfolio_Analysis.ipynb           # Multi-stock portfolios
│   ├── 08_Correlation_Analysis.ipynb         # Correlation and covariance
│   ├── 09_Advanced_Scenarios.ipynb           # Stress testing, scenarios
│   ├── 10_Backtesting_Validation.ipynb       # Model validation
│   └── 11_Complete_Analysis_Dashboard.ipynb  # Full integrated analysis
├── src/
│   ├── __init__.py
│   ├── data_fetcher.py                       # TSX data collection
│   ├── monte_carlo.py                        # MC simulation engine
│   ├── risk_metrics.py                       # Risk calculations
│   ├── portfolio_analysis.py                 # Portfolio tools
│   └── visualization.py                      # Plotting utilities
├── data/
│   ├── raw/                                  # Raw downloaded data
│   └── processed/                            # Processed data
├── results/
│   ├── simulations/                          # Simulation outputs
│   ├── plots/                                # Generated plots
│   └── reports/                              # Analysis reports
├── requirements.txt                          # Python dependencies
├── config.yaml                               # Configuration settings
└── .gitignore

## 🚀 Quick Start

### 1. Installation

```bash
# Clone or navigate to the project
cd TSX-Monte-Carlo-Analysis

# Create virtual environment
python3 -m venv venv
source venv/bin/activate  # On macOS/Linux

# Install dependencies
pip install -r requirements.txt
```

### 2. Basic Usage

```python
from src.data_fetcher import fetch_tsx_data
from src.monte_carlo import MonteCarloSimulator
import pandas as pd

# Fetch TSX data
tsx_data = fetch_tsx_data(['RY.TO', 'TD.TO', 'BNS.TO'], period='5y')

# Run simulation
simulator = MonteCarloSimulator(tsx_data['RY.TO'], num_simulations=10000)
results = simulator.simulate(days=252)  # 1 year ahead

# Analyze results
print(results.summary_statistics())
```

### 3. Run Notebooks

```bash
jupyter notebook notebooks/01_Data_Collection_TSX.ipynb
```

## 📚 Notebooks Guide

### Beginner Level
1. **01_Data_Collection_TSX** - Learn to fetch and explore TSX data
2. **02_Descriptive_Statistics** - Basic statistical analysis
3. **03_Monte_Carlo_Basics** - Introduction to simulation concepts

### Intermediate Level
4. **04_GBM_Model_Theory** - Mathematical foundation of price models
5. **05_Single_Stock_Simulation** - Simulate individual stock prices
6. **06_Risk_Analysis_VaR_ES** - Calculate risk metrics

### Advanced Level
7. **07_Portfolio_Analysis** - Multi-stock analysis
8. **08_Correlation_Analysis** - Understanding correlation effects
9. **09_Advanced_Scenarios** - Stress testing and scenarios
10. **10_Backtesting_Validation** - Model validation techniques

### Integrated Analysis
11. **11_Complete_Analysis_Dashboard** - Full end-to-end analysis

## 🔧 Configuration

Edit `config.yaml` to customize:

```yaml
# TSX Stocks
stocks:
  - RY.TO    # Royal Bank
  - TD.TO    # Toronto-Dominion
  - BNS.TO   # Bank of Nova Scotia
  - CM.TO    # Canadian Imperial Bank
  - BMO.TO   # Bank of Montreal

# Simulation Parameters
simulation:
  num_simulations: 10000
  days: 252              # 1 trading year
  confidence_level: 0.95 # For VaR/ES

# Data Parameters
data:
  period: 5y
  interval: 1d
```

## 📊 Key Concepts

### Geometric Brownian Motion (GBM)

The fundamental model for stock prices:

$$dS = \mu S dt + \sigma S dW$$

Where:
- $S$ = Stock price
- $\mu$ = Drift (expected return)
- $\sigma$ = Volatility
- $dW$ = Wiener process increment

### Monte Carlo Simulation

Generate thousands of possible price paths to analyze:
- Future price distributions
- Risk metrics (VaR, ES)
- Confidence intervals
- Scenario analysis

### Risk Metrics

- **VaR (Value at Risk)**: Maximum loss at confidence level
- **ES (Expected Shortfall)**: Average loss beyond VaR
- **Sharpe Ratio**: Risk-adjusted return
- **Max Drawdown**: Largest peak-to-trough decline

## 📈 Output Examples

### Single Stock Simulation
- Price path visualizations (10,000 paths)
- Distribution of final prices
- Confidence intervals
- Risk metrics summary

### Portfolio Analysis
- Correlation heatmap
- Efficient frontier
- Portfolio returns distribution
- Component contributions

### Risk Analysis
- VaR and ES estimates
- Stress testing results
- Scenario comparisons
- Backtesting accuracy

## 🛠️ Technologies Used

- **Python 3.8+** - Programming language
- **NumPy** - Numerical computations
- **Pandas** - Data manipulation
- **SciPy** - Statistical analysis
- **Scikit-learn** - Machine learning utilities
- **yfinance** - Financial data collection
- **Matplotlib/Seaborn** - Visualization
- **Jupyter** - Interactive notebooks
- **PyYAML** - Configuration management

## 📝 Requirements

See `requirements.txt` for full dependencies:

```
numpy>=1.21.0
pandas>=1.3.0
scipy>=1.7.0
scikit-learn>=0.24.0
matplotlib>=3.4.0
seaborn>=0.11.0
yfinance>=0.1.70
jupyter>=1.0.0
pyyaml>=5.4.0
```

## 🎓 Learning Outcomes

After completing this project, you will understand:
- How to collect and analyze real financial data
- Monte Carlo simulation principles and applications
- Risk measurement and management
- Portfolio optimization and analysis
- Statistical modeling of stock prices
- Backtesting and model validation
- Financial data visualization

## 📊 TSX Companies Included

### Banks & Financials
- **RY.TO** - Royal Bank of Canada
- **TD.TO** - Toronto-Dominion Bank
- **BNS.TO** - Bank of Nova Scotia
- **CM.TO** - Canadian Imperial Bank of Commerce
- **BMO.TO** - Bank of Montreal
- **EMA.TO** - Emera Incorporated

### Energy
- **CNQ.TO** - Canadian Natural Resources
- **SU.TO** - Suncor Energy
- **CVE.TO** - Cenovus Energy

### Mining & Materials
- **BRP.TO** - BRP Inc.
- **ABX.TO** - Barrick Gold Corporation
- **WPM.TO** - Wheaton Precious Metals

### Technology & Telecom
- **BCE.TO** - Bell Canada Enterprises
- **RCI.B.TO** - Rogers Communications
- **LSPD.TO** - Lightspeed Commerce Inc.

### Utilities & Consumer
- **T.TO** - Telus Corporation
- **NWC.TO** - Northwest Company

## 💡 Tips

1. **Start Small**: Begin with 1-2 stocks, then expand to portfolios
2. **Use Multiple Years**: 3-5 years of data for robust parameter estimation
3. **Check Assumptions**: Validate GBM assumptions against real data
4. **Compare Scenarios**: Run multiple simulations with different parameters
5. **Backtest Often**: Compare predictions to actual outcomes

## ⚠️ Disclaimer

This project is for **educational purposes only**. 

- Monte Carlo simulations are **not guaranteed forecasts**
- Past performance doesn't guarantee future results
- Use these analyses as **one tool** among many for decision-making
- Consult with financial advisors before making investment decisions
- Market conditions can change rapidly and unexpectedly

## 🤝 Contributing

Feel free to:
- Report issues
- Suggest improvements
- Add new stock symbols
- Implement additional risk metrics
- Enhance visualizations

## 📝 License

MIT License - See LICENSE file for details

## 👤 Author

Sasanka Srikakolapu
- GitHub: [@sasanka319589](https://github.com/sasanka319589)
- Email: sasanka.srikakolapu@gmail.com

---

**Last Updated**: April 2026
**Status**: Ready for Analysis 🚀
