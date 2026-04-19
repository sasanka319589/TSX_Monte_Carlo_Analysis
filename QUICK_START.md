# TSX Monte Carlo Analysis Project - Setup Complete ✅

## Project Structure Created

Your Monte Carlo analysis project for the Toronto Stock Exchange is now ready! Here's what was created:

### 📁 Project Layout

```
TSX-Monte-Carlo-Analysis/
├── notebooks/
│   ├── 01_Quick_Start_TSX_Analysis.ipynb     ← START HERE!
│   ├── 02_Data_Collection_TSX.ipynb          (To be created)
│   ├── 03_Descriptive_Statistics.ipynb       (To be created)
│   ├── 04_Monte_Carlo_Basics.ipynb           (To be created)
│   ├── 05_GBM_Model_Theory.ipynb             (To be created)
│   ├── 06_Single_Stock_Simulation.ipynb      (To be created)
│   ├── 07_Risk_Analysis_VaR_ES.ipynb         (To be created)
│   └── ... (and more)
├── src/
│   ├── __init__.py                           ✅ Package initialization
│   ├── data_fetcher.py                       ✅ Fetch TSX data from yfinance
│   ├── monte_carlo.py                        ✅ MC simulation engine (GBM)
│   ├── risk_metrics.py                       ✅ Risk calculations (VaR, ES, Sharpe)
│   └── visualization.py                      ✅ Plotting utilities
├── data/
│   ├── raw/                                  📂 For storing raw data
│   └── processed/                            📂 For processed data
├── results/
│   ├── simulations/                          📂 For simulation outputs
│   ├── plots/                                📂 For generated plots
│   └── reports/                              📂 For analysis reports
├── config.yaml                               ✅ Configuration settings
├── requirements.txt                          ✅ Python dependencies
├── .gitignore                                ✅ Git ignore file
└── README.md                                 ✅ Full documentation
```

## 🚀 Quick Start

### 1. Install Dependencies

```bash
cd /Users/sasankasrikakolapu/Downloads/TSX-Monte-Carlo-Analysis

# Create virtual environment
python3 -m venv venv
source venv/bin/activate

# Install dependencies
pip install -r requirements.txt
```

### 2. Run the Quick Start Notebook

```bash
jupyter notebook notebooks/01_Quick_Start_TSX_Analysis.ipynb
```

### 3. What You'll Learn

The quick start notebook demonstrates:
- ✅ Fetching real TSX stock data
- ✅ Calculating returns and volatility
- ✅ Running 10,000 Monte Carlo simulations
- ✅ Visualizing price paths with percentiles
- ✅ Computing Value at Risk (VaR)
- ✅ Analyzing confidence intervals
- ✅ Comparing risk metrics across stocks

## 📊 Key Features Implemented

### Data Fetcher (`src/data_fetcher.py`)
- Fetch historical TSX data using yfinance
- Calculate returns and volatility
- Correlation and covariance matrices
- Support for multiple stocks and portfolios

### Monte Carlo Engine (`src/monte_carlo.py`)
- **Geometric Brownian Motion** simulation
- 10,000+ configurable price paths
- Single stock and portfolio simulations
- Percentile calculations
- Confidence intervals

### Risk Analysis (`src/risk_metrics.py`)
- **Value at Risk (VaR)**: Maximum loss at 95% confidence
- **Expected Shortfall (ES)**: Average loss beyond VaR
- **Sharpe Ratio**: Risk-adjusted return
- **Sortino Ratio**: Downside risk-adjusted return
- **Maximum Drawdown**: Largest peak-to-trough decline
- **Calmar Ratio**: Return per unit of drawdown

### Visualization (`src/visualization.py`)
- Price path plots with 100 simulations
- Final price distribution histograms
- Return distribution plots
- Cumulative return curves
- Confidence interval visualizations
- Risk metric comparisons
- Correlation heatmaps

## 💡 Usage Examples

### Example 1: Quick Simulation

```python
from src.data_fetcher import fetch_tsx_data
from src.monte_carlo import MonteCarloSimulator
import matplotlib.pyplot as plt

# Fetch data
data = fetch_tsx_data('RY.TO', period='3y')

# Run simulation
simulator = MonteCarloSimulator(data, num_simulations=10000)
results = simulator.simulate(days=252)

# Get statistics
stats = simulator.get_summary_statistics()
print(stats)

# Confidence interval
ci_lower, ci_upper = simulator.get_confidence_interval(0.95)
print(f"95% CI: [${ci_lower:.2f}, ${ci_upper:.2f}]")
```

### Example 2: Risk Analysis

```python
from src.data_fetcher import TSXDataFetcher
from src.risk_metrics import RiskAnalyzer

# Fetch multiple stocks
fetcher = TSXDataFetcher(period='3y')
data = fetcher.fetch_multiple_stocks(['RY.TO', 'TD.TO', 'BNS.TO'])
returns = fetcher.get_returns(data)

# Analyze risk
analyzer = RiskAnalyzer(returns)
var_95 = analyzer.value_at_risk(0.95)
sharpe = analyzer.sharpe_ratio()
mdd = analyzer.maximum_drawdown()

print(f"VaR: {var_95}")
print(f"Sharpe Ratio: {sharpe}")
print(f"Max Drawdown: {mdd}")
```

### Example 3: Portfolio Simulation

```python
from src.monte_carlo import PortfolioMonteCarloSimulator

# Simulate portfolio with equal weights
simulator = PortfolioMonteCarloSimulator(
    returns_data=returns,
    weights={'RY.TO': 0.33, 'TD.TO': 0.33, 'BNS.TO': 0.34},
    num_simulations=10000
)

results = simulator.simulate(days=252)
stats = simulator.get_summary_statistics()
print(stats)
```

## 📈 TSX Stocks Included

### Banks & Financials
- **RY.TO** - Royal Bank of Canada
- **TD.TO** - Toronto-Dominion Bank
- **BNS.TO** - Bank of Nova Scotia
- **CM.TO** - Canadian Imperial Bank of Commerce
- **BMO.TO** - Bank of Montreal

### Energy Sector
- **CNQ.TO** - Canadian Natural Resources
- **SU.TO** - Suncor Energy
- **CVE.TO** - Cenovus Energy

### Mining & Metals
- **ABX.TO** - Barrick Gold Corporation
- **WPM.TO** - Wheaton Precious Metals

### Technology & Telecom
- **BCE.TO** - Bell Canada Enterprises
- **RCI.B.TO** - Rogers Communications
- **LSPD.TO** - Lightspeed Commerce Inc.

## 🎓 Learning Path

### Beginner
1. Read the README.md
2. Run `01_Quick_Start_TSX_Analysis.ipynb`
3. Understand basic concepts in the notebook

### Intermediate
4. Create additional notebooks for data collection
5. Implement your own simulations
6. Calculate risk metrics on your own

### Advanced
7. Portfolio optimization
8. Stress testing scenarios
9. Backtesting validation
10. Custom model development

## ⚙️ Configuration

Edit `config.yaml` to customize:

```yaml
# Add/remove stocks
stocks:
  banks:
    - symbol: RY.TO
      name: Royal Bank of Canada
    # Add more stocks here

# Change simulation parameters
simulation:
  num_simulations: 10000  # Change simulation count
  days: 252               # Change forecast horizon
  confidence_level: 0.95  # Change confidence level

# Modify data collection
data:
  period: 5y              # Change historical period
  interval: 1d            # Change data frequency
```

## 📚 Key Concepts

### Geometric Brownian Motion (GBM)

The mathematical model underlying our simulations:

$$dS = \mu S dt + \sigma S dW_t$$

Where:
- $S$ = Stock price
- $\mu$ = Drift (expected return)
- $\sigma$ = Volatility (standard deviation)
- $dW_t$ = Random increment (Wiener process)

### Value at Risk (VaR)

VaR at 95% confidence means there's a 95% probability that losses won't exceed the VaR amount.

### Expected Shortfall (ES)

ES (also called Conditional VaR) is the average loss when VaR is exceeded - it captures tail risk.

### Sharpe Ratio

$$\text{Sharpe} = \frac{\text{Return} - r_f}{\text{Volatility}}$$

Measures excess return per unit of risk (higher is better).

## 🛠️ Technologies Used

- **Python 3.8+** - Programming language
- **NumPy** - Numerical computing
- **Pandas** - Data manipulation
- **SciPy** - Statistical functions
- **Matplotlib/Seaborn** - Visualization
- **yfinance** - Financial data
- **Jupyter** - Interactive notebooks
- **PyYAML** - Configuration

## ⚠️ Disclaimer

This project is for **educational purposes only**:
- Monte Carlo simulations are **not guaranteed forecasts**
- Past performance doesn't guarantee future results
- Use as **one tool** among many for decision-making
- Consult financial advisors before investing
- Market conditions change rapidly and unexpectedly

## 🤝 Next Steps

1. ✅ **Install dependencies**: `pip install -r requirements.txt`
2. ✅ **Run quick start**: `jupyter notebook notebooks/01_Quick_Start_TSX_Analysis.ipynb`
3. ✅ **Create more notebooks**: Add detailed analysis notebooks
4. ✅ **Implement features**: Add portfolio optimization, backtesting
5. ✅ **Share insights**: Export results and create reports

## 📞 Support & Resources

- **Jupyter Documentation**: https://jupyter.org/
- **yfinance**: https://github.com/ranaroussi/yfinance
- **NumPy**: https://numpy.org/
- **Pandas**: https://pandas.pydata.org/
- **Matplotlib**: https://matplotlib.org/

---

**🎉 Your TSX Monte Carlo analysis project is ready to use!**

Start with the quick start notebook and explore the powerful analytics capabilities built into this project.

**Happy analyzing! 📊**
