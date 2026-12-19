# Macro Regression Practice
Consumption function for US quarterly data (1959-2009) using Python, SQL (SQLite) and statsmodels.

## What I did
1. Loaded and inspected the statsmodels macrodata dataset (load_data.py)
2. SQL in SQLite: decade summaried, rolling 4-quarter average, subquery filter (sql_practice.py)
3. Log-log OLS of real consumption on real GDP with residual, Q-Q and Durbin-Watson checks (regression.py)

## Result
## Results
- Levels (log-log): elasticity 1.07 and R² 0.999, but Durbin-Watson is 0.24, so residuals are strongly autocorrelated (rho about 0.88). Both series trend, so the t-statistics are unreliable (spurious regression).
- Growth rates (differenced logs): slope 0.52 (95% CI 0.44 to 0.60), R² 0.43, Durbin-Watson 2.20. A 1-point higher quarterly GDP growth goes with about 0.5-point higher consumption growth. Residuals pass the normality check (Jarque-Bera p = 0.43).

## Limitation
One explanatory variable only. Consumption likely also depends on disposable income and lags, and this shows association, not causation.

## Run it
    pip install pandas numpy statsmodels matplotlib
    python load_data.py
    python sql_practice.py
    python regression.py