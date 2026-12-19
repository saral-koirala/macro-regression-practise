import numpy as np
import pandas as pd
import statsmodels.api as sm
import matplotlib.pyplot as plt
from statsmodels.stats.stattools import durbin_watson
df = pd.read_csv("macrodata.csv")
df["ln_cons"] = np.log(df["realcons"])
df["ln_gdp"] = np.log(df["realgdp"])
d = df[["ln_cons", "ln_gdp"]].diff().dropna()

model = sm.OLS(df["ln_cons"], sm.add_constant(df["ln_gdp"])).fit()
print(model.summary())
print("Durbin-Watson:", durbin_watson(model.resid))

fig, axes = plt.subplots(1, 3, figsize=(15,4))
axes[0].scatter(model.fittedvalues, model.resid, s = 10)
axes[0].axhline(0, color="red")
axes[0].set(title="Residuals vs fitted", xlabel="Fitted", ylabel="Residual")
sm.qqplot(model.resid, line="s", ax=axes[1])
axes[1].set_title("Normal Q-Q")
axes[2].plot(model.resid.values)
axes[2].set(title="Residuals over time", xlabel="Quarter index")
plt.tight_layout()
plt.savefig("diagnostics.png", dpi=150)
plt.show()
