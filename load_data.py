import statsmodels.api as sm
df = sm.datasets.macrodata.load_pandas().data
print(df.shape)
print(df.dtypes)
print(df.isna().sum())
print(df[["year", "quarter", "realgdp", "realcons", "unemp", "infl"]].describe())
df.to_csv("macrodata.csv", index=False)
