import sqlite3
import pandas as pd

df = pd.read_csv("macrodata.csv")
conn = sqlite3.connect("macro.db")
df.to_sql("macro", conn, if_exists="replace", index=False)
q1 = """
SELECT CAST(year/10 AS INTEGER)*10 AS decade,
    ROUND(AVG(unemp), 2) AS avg_unemp,
    ROUND(AVG(infl), 2) AS avg_infl,
    COUNT(*) AS n_quarters
FROM macro
GROUP BY decade
ORDER BY decade;"""
q2 = """
SELECT year, quarter, unemp,
    ROUND(AVG(unemp) OVER (ORDER BY year, quarter
        ROWS BETWEEN 3 PRECEDING AND CURRENT ROW), 2) AS unemp_4q_avg
FROM macro
ORDER BY year, quarter
LIMIT 12;
"""
q3 = """
SELECT year, quarter, unemp
FROM macro
WHERE unemp > (SELECT AVG(unemp) FROM macro)
ORDER BY unemp DESC
LIMIT 10;
"""
for q in (q1, q2, q3):
    print(pd.read_sql_query(q, conn), "\n")
