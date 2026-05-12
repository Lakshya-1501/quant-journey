# quant-journey

Self-directed study log documenting my path into quantitative finance.
Started May 2026. Updated every week.

---

## What this is

I'm building the skills to work as a quant researcher or quant developer.
This repo is my public learning journal — every week's code, analysis, 
and notes get pushed here so progress is visible and accountable.

Stack: Python · NumPy · Pandas · SciPy · Matplotlib · yfinance

---

## Progress

| Week | Topic | Status |
|------|-------|--------|
| 1 | Python foundations, NumPy, market data basics | ✅ Done |
| 2 | Pandas, time series, rolling statistics | 🔄 In progress |
| 3 | Probability, distributions, hypothesis testing | ⬜ Upcoming |
| 4 | First strategy backtest | ⬜ Upcoming |

---

## Week 1 — foundations

**NumPy exercises** (`week-01/numpy-exercises/`)

Five exercises building up from arrays to linear algebra:

- `01_matrix_returns.py` — 5×5 return matrix, row/column mean and std
- `02_portfolio_weights.py` — portfolio return via `np.dot` and `@` operator
- `03_broadcasting.py` — excess returns over benchmark without a for loop
- `04_coin_flip_simulation.py` — Monte Carlo simulation, Law of Large Numbers
- `05_eigenvalues.py` — eigendecomposition of a covariance matrix, verified by hand

**Market data analysis** (`week-01/market-data/`)

- Downloaded Nifty 50 data (2020–present) using `yfinance`
- Computed daily returns, plotted price chart and return histogram
- Key finding: 95% of daily moves fall within ±2%. Distribution is roughly 
  bell-shaped but not normal — fat tails mean extreme days (±8–12%) occur 
  far more often than Gaussian models predict. Left tail is heavier than right: 
  crashes are sharper than rallies. Any risk model assuming normality 
  underestimates real-world crash probability.

**Reading this week**
- *My Life as a Quant* — Emanuel Derman (Ch 1–7)
- Wilmott Forums — read 10 practitioner threads, summarised in `notes/`
- Quantitative Finance Stack Exchange — 15 top-voted Q&As

---

## Setup

```bash
git clone https://github.com/lakshyagarg/quant-journey.git
cd quant-journey
pip install numpy pandas matplotlib scipy yfinance seaborn
```

Run any exercise:
```bash
python week-01/numpy-exercises/01_matrix_returns.py
```

---

## Reading list

| Book | Author | Status |
|------|--------|--------|
| My Life as a Quant | Emanuel Derman | 🔄 Reading |
| Options, Futures & Other Derivatives | John Hull | ⬜ Upcoming |
| Paul Wilmott on Quantitative Finance | Paul Wilmott | ⬜ Upcoming |
| Advances in Financial ML | Marcos López de Prado | ⬜ Upcoming |

---

*This repo is a living document. Commit history shows the actual pace of work.*