# Installation Guide - TSX Monte Carlo Analysis

## 🚀 Quick Installation (2 minutes)

### Option 1: Automatic Installation (Recommended)

**Mac/Linux:**
```bash
cd ~/Downloads/TSX-Monte-Carlo-Analysis
chmod +x install.sh
./install.sh
```

The script will automatically:
- ✅ Create virtual environment
- ✅ Install all dependencies
- ✅ Verify installation

---

## 📋 Manual Installation (Step-by-Step)

### Step 1: Navigate to Project

```bash
cd ~/Downloads/TSX-Monte-Carlo-Analysis
```

### Step 2: Create Virtual Environment

```bash
python3 -m venv venv
```

This creates an isolated Python environment for this project.

### Step 3: Activate Virtual Environment

**Mac/Linux:**
```bash
source venv/bin/activate
```

You should see `(venv)` at the beginning of your terminal prompt.

### Step 4: Upgrade pip

```bash
pip install --upgrade pip
```

### Step 5: Install Dependencies

```bash
pip install -r requirements.txt
```

**Expected output:**
```
Successfully installed numpy-1.21.x pandas-1.3.x matplotlib-3.4.x ...
```

**Installation time:** 2-5 minutes (depending on internet speed)

### Step 6: Verify Installation

```bash
python -c "import yfinance; print('✅ yfinance installed')"
```

If you see the checkmark, you're ready to go!

---

## 🎯 Launching the Project

### 1. Start Jupyter Notebook

Make sure virtual environment is activated (you should see `(venv)` in prompt):

```bash
jupyter notebook
```

Your browser will open automatically. If not, look for a URL like:
```
http://localhost:8888/?token=...
```

### 2. Open the Quick Start Notebook

Navigate to: `notebooks/01_Quick_Start_TSX_Analysis.ipynb`

Click to open.

### 3. Run the Notebook

- Click on the first cell with code
- Press: **Shift + Enter** (or click "Run" button)
- Wait for output before running next cell
- Continue through all cells

---

## ⚠️ Troubleshooting

### Problem: "ModuleNotFoundError: No module named 'yfinance'"

**Solution:** You forgot to activate the virtual environment.

```bash
# Check if (venv) appears in your prompt
# If not, activate it:
source venv/bin/activate
```

### Problem: "pip: command not found"

**Solution:** You need Python 3 installed. Try:

```bash
python3 -m pip install --upgrade pip
python3 -m pip install -r requirements.txt
```

### Problem: "Connection error" when fetching data

**Solution:** Check your internet connection. yfinance servers might be temporarily down. Try again in a few minutes.

### Problem: Notebook kernel crashes

**Solution:** Your computer might not have enough memory for 10,000 simulations. Reduce to 5,000 in the notebook:

```python
simulator = MonteCarloSimulator(
    price_data=stock_price_data,
    num_simulations=5000,  # Changed from 10000
    random_seed=42
)
```

### Problem: "jupyter: command not found"

**Solution:** Make sure virtual environment is activated:

```bash
source venv/bin/activate
jupyter notebook
```

### Problem: Plots don't show in notebook

**Solution:** Add this line to the first code cell:

```python
%matplotlib inline
```

---

## 📦 What Gets Installed

The `requirements.txt` file installs 11 packages:

| Package | Purpose | Version |
|---------|---------|---------|
| numpy | Numerical computing | ≥1.21.0 |
| pandas | Data manipulation | ≥1.3.0 |
| scipy | Statistics & science | ≥1.7.0 |
| scikit-learn | Machine learning | ≥0.24.0 |
| matplotlib | Plotting | ≥3.4.0 |
| seaborn | Statistical plots | ≥0.11.0 |
| yfinance | Financial data | ≥0.1.70 |
| jupyter | Notebooks | ≥1.0.0 |
| notebook | Notebook interface | ≥6.4.0 |
| pyyaml | Configuration | ≥5.4.0 |
| plotly | Interactive plots | ≥5.0.0 |

---

## ✅ Verification Checklist

After installation, verify everything works:

- [ ] Virtual environment created (`venv` folder exists)
- [ ] Virtual environment activates without errors
- [ ] `pip list` shows all 11 packages
- [ ] `python -c "import yfinance"` runs without error
- [ ] `jupyter notebook` opens in browser
- [ ] First notebook cell runs without errors

---

## 🆘 Still Having Issues?

### Check Your Python Version

You need Python 3.8 or higher:

```bash
python3 --version
```

Should output something like: `Python 3.9.x` or higher

### Check Virtual Environment

```bash
which python
```

Should show path like: `.../venv/bin/python`

### Check Installed Packages

```bash
pip list
```

Should show all packages from requirements.txt

### Check Internet Connection

```bash
curl https://query1.finance.yahoo.com/
```

If this fails, check your internet connection.

---

## 🔄 Deactivating Environment

When you're done working on the project:

```bash
deactivate
```

The `(venv)` should disappear from your prompt.

---

## 🔁 Re-activating Later

Each time you want to work on the project again:

```bash
cd ~/Downloads/TSX-Monte-Carlo-Analysis
source venv/bin/activate
jupyter notebook
```

---

## 📚 Next Steps

Once installation is complete:

1. ✅ Open the quick start notebook
2. ✅ Run the first few cells to fetch data
3. ✅ Run the Monte Carlo simulation
4. ✅ View the visualizations
5. ✅ Calculate risk metrics

**Estimated time:** 5-10 minutes for first run

---

## 💡 Pro Tips

### Tip 1: Keep Virtual Environment Active

Always activate the virtual environment before running notebooks or Python scripts.

### Tip 2: Update Packages

To update packages later:

```bash
pip install --upgrade -r requirements.txt
```

### Tip 3: Create Multiple Environments

You can create different virtual environments for different projects:

```bash
python3 -m venv venv_analysis
source venv_analysis/bin/activate
```

### Tip 4: Use Conda (Alternative)

If you have Anaconda installed, you can use:

```bash
conda create -n tsx-analysis python=3.9
conda activate tsx-analysis
pip install -r requirements.txt
```

---

## 📞 Support

If you encounter issues not listed here:

1. **Check README.md** - Full documentation
2. **Check QUICK_START.md** - Quick reference
3. **Review error messages carefully** - Often indicate the solution
4. **Search Google** - Most Python/Jupyter issues have online solutions

---

**You're all set! Happy analyzing! 📊**

