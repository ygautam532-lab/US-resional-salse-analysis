"""
US Regional Sales Data — Exploratory Data Analysis
====================================================
Dataset: 421,570 weekly sales records across 45 stores & 81 departments (2010–2012)

Run: python analysis.py
"""

import pandas as pd
import matplotlib.pyplot as plt
import matplotlib.ticker as mticker
import seaborn as sns
import warnings

warnings.filterwarnings("ignore")

# ── Style ─────────────────────────────────────────────────────────────────────
sns.set_theme(style="darkgrid", palette="muted")
plt.rcParams.update({"figure.dpi": 120, "figure.facecolor": "#0f0f0f",
                     "axes.facecolor": "#1a1a2e", "axes.labelcolor": "white",
                     "xtick.color": "white", "ytick.color": "white",
                     "text.color": "white", "grid.color": "#2e2e4e"})

# ── Load Data ──────────────────────────────────────────────────────────────────
print("Loading data...")
df = pd.read_csv("sales_data-set.csv")
df["Date"] = pd.to_datetime(df["Date"], dayfirst=True)
df["Year"]  = df["Date"].dt.year
df["Month"] = df["Date"].dt.month
df["YearMonth"] = df["Date"].dt.to_period("M")

print(f"  Rows:   {len(df):,}")
print(f"  Stores: {df['Store'].nunique()}")
print(f"  Depts:  {df['Dept'].nunique()}")
print(f"  Range:  {df['Date'].min().date()} → {df['Date'].max().date()}")
print(f"  Total Revenue: ${df['Weekly_Sales'].sum()/1e9:.2f}B\n")

# ── 1. Monthly Revenue Trend ───────────────────────────────────────────────────
monthly = df.groupby("YearMonth")["Weekly_Sales"].sum().reset_index()
monthly["Date"] = monthly["YearMonth"].dt.to_timestamp()
monthly["Sales_M"] = monthly["Weekly_Sales"] / 1e6

fig, axes = plt.subplots(2, 2, figsize=(14, 10))
fig.suptitle("US Regional Sales — Data Analysis", fontsize=16, fontweight="bold",
             color="white", y=1.01)

ax = axes[0, 0]
ax.plot(monthly["Date"], monthly["Sales_M"], color="#00d4ff", linewidth=2)
ax.fill_between(monthly["Date"], monthly["Sales_M"], alpha=0.15, color="#00d4ff")
ax.set_title("Monthly Revenue Trend (All Stores)", color="white")
ax.set_ylabel("Revenue ($M)")
ax.yaxis.set_major_formatter(mticker.FuncFormatter(lambda x, _: f"${x:.0f}M"))

# ── 2. Top 10 Stores ──────────────────────────────────────────────────────────
top_stores = (df.groupby("Store")["Weekly_Sales"].sum()
               .sort_values(ascending=False).head(10) / 1e6)

ax = axes[0, 1]
colors = ["#ff6b6b" if i == 0 else "#00d4ff" for i in range(len(top_stores))]
bars = ax.barh(top_stores.index.astype(str), top_stores.values, color=colors)
ax.set_title("Top 10 Stores by Total Revenue", color="white")
ax.set_xlabel("Revenue ($M)")
ax.xaxis.set_major_formatter(mticker.FuncFormatter(lambda x, _: f"${x:.0f}M"))
ax.invert_yaxis()
for bar, val in zip(bars, top_stores.values):
    ax.text(val + 1, bar.get_y() + bar.get_height()/2,
            f"${val:.1f}M", va="center", color="white", fontsize=8)

# ── 3. Holiday vs Non-Holiday ─────────────────────────────────────────────────
hol_avg = df.groupby("IsHoliday")["Weekly_Sales"].mean()
ax = axes[1, 0]
ax.bar(["Non-Holiday", "Holiday"], hol_avg.values,
       color=["#4ecdc4", "#ff6b6b"], width=0.5, edgecolor="white", linewidth=0.5)
ax.set_title("Avg Weekly Sales: Holiday vs Non-Holiday", color="white")
ax.set_ylabel("Avg Weekly Sales ($)")
ax.yaxis.set_major_formatter(mticker.FuncFormatter(lambda x, _: f"${x:,.0f}"))
for i, v in enumerate(hol_avg.values):
    ax.text(i, v + 100, f"${v:,.0f}", ha="center", color="white", fontweight="bold")

# ── 4. Top 10 Departments ─────────────────────────────────────────────────────
top_dept = (df.groupby("Dept")["Weekly_Sales"].sum()
             .sort_values(ascending=False).head(10) / 1e6)

ax = axes[1, 1]
ax.bar(top_dept.index.astype(str), top_dept.values,
       color=sns.color_palette("cool", len(top_dept)),
       edgecolor="white", linewidth=0.5)
ax.set_title("Top 10 Departments by Revenue", color="white")
ax.set_xlabel("Department ID")
ax.set_ylabel("Revenue ($M)")
ax.yaxis.set_major_formatter(mticker.FuncFormatter(lambda x, _: f"${x:.0f}M"))

plt.tight_layout()
plt.savefig("sales_analysis.png", bbox_inches="tight",
            facecolor="#0f0f0f", dpi=150)
plt.show()
print("Chart saved → sales_analysis.png")

# ── Summary Stats ──────────────────────────────────────────────────────────────
print("\n── Summary Statistics ────────────────────────────────")
print(df["Weekly_Sales"].describe().apply(lambda x: f"${x:,.2f}"))

print("\n── YoY Sales ─────────────────────────────────────────")
yoy = df.groupby("Year")["Weekly_Sales"].sum()
for yr, sales in yoy.items():
    print(f"  {yr}: ${sales/1e9:.3f}B")

print("\n── Holiday Sales Lift ────────────────────────────────")
hol_mean  = df[df["IsHoliday"]]["Weekly_Sales"].mean()
reg_mean  = df[~df["IsHoliday"]]["Weekly_Sales"].mean()
lift      = (hol_mean - reg_mean) / reg_mean * 100
print(f"  Regular weeks:  ${reg_mean:,.2f}")
print(f"  Holiday weeks:  ${hol_mean:,.2f}")
print(f"  Lift:           +{lift:.1f}%")
