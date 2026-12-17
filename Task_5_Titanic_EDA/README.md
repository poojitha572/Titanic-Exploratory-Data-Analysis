# Task 5 — Titanic Exploratory Data Analysis
## Contents
- `notebooks/Titanic_EDA.ipynb` — complete notebook using `.info()`, `.describe()`, `.value_counts()`, histograms, boxplots, scatter/relationship exploration, `sns.pairplot()` and `sns.heatmap()`.
- `data/` — place the downloaded Titanic CSV here. The notebook downloads it automatically on first run if absent.
- `src/run_eda.py` — compact script that creates selected plots.
- `reports/Titanic_EDA_Findings.pdf` — written findings and interpretation.

## Run
```bash
pip install -r requirements.txt
jupyter notebook notebooks/Titanic_EDA.ipynb
```
Internet access is needed on first run if `data/titanic.csv` is not already present. Source: https://github.com/mwaskom/seaborn-data (BSD-licensed Seaborn example dataset).
