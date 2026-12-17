"""Run a compact Titanic EDA and save plots. Requires internet on first run if CSV absent."""
from pathlib import Path
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

ROOT = Path(__file__).resolve().parents[1]
data_path = ROOT / "data" / "titanic.csv"
if data_path.exists():
    df = pd.read_csv(data_path)
else:
    url = "https://raw.githubusercontent.com/mwaskom/seaborn-data/master/titanic.csv"
    df = pd.read_csv(url)
    data_path.parent.mkdir(parents=True, exist_ok=True)
    df.to_csv(data_path, index=False)

out = ROOT / "reports" / "figures"
out.mkdir(parents=True, exist_ok=True)
sns.set_theme(style="whitegrid")
fig, ax = plt.subplots(figsize=(7,4))
sns.barplot(data=df, x="sex", y="survived", errorbar=None, ax=ax)
ax.set(title="Survival rate by sex", ylabel="Survival rate")
fig.tight_layout(); fig.savefig(out/"survival_by_sex.png", dpi=160); plt.close(fig)
fig, ax = plt.subplots(figsize=(7,4))
sns.barplot(data=df, x="class", y="survived", order=["First","Second","Third"], errorbar=None, ax=ax)
ax.set(title="Survival rate by passenger class", ylabel="Survival rate")
fig.tight_layout(); fig.savefig(out/"survival_by_class.png", dpi=160); plt.close(fig)
fig, ax = plt.subplots(figsize=(7,4))
sns.heatmap(df[["survived","pclass","age","sibsp","parch","fare"]].corr(), annot=True, cmap="coolwarm", center=0, ax=ax)
ax.set_title("Correlation heatmap")
fig.tight_layout(); fig.savefig(out/"correlation_heatmap.png", dpi=160); plt.close(fig)
print("Rows:", len(df), "| Survival rate:", round(df.survived.mean()*100,1), "%")
print("Plots saved to", out)
