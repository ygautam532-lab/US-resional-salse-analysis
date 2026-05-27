# 🛒 US Regional Sales Data — Analysis & Visualization

> A deep-dive into **421,570 weekly sales records** across 45 stores and 81 departments (2010–2012), built with Python and visualized in Tableau.

---

## 📊 Project Overview

This project analyzes retail sales performance across US regional stores using a real-world dataset. It uncovers trends in weekly revenue, the impact of holidays on sales, top-performing stores and departments, and year-over-year growth.

The dataset was visualized using **Tableau** (`.twbx` workbook included) and analyzed with **Python (pandas, matplotlib, seaborn)**.

---

## 📁 Repository Structure

```
us-regional-sales/
│
├── sales_data-set.csv                  # Raw dataset (421,570 rows)
├── US_REGIONAL_SALES_DATA.twbx         # Tableau workbook (interactive dashboard)
├── analysis.py                         # Python EDA script
├── requirements.txt                    # Python dependencies
└── README.md                           # This file
```

---

## 📈 Key Insights

| Metric | Value |
|---|---|
| 📦 Total Records | 421,570 |
| 🏪 Stores Analyzed | 45 |
| 🗂️ Departments | 81 |
| 📅 Date Range | Feb 2010 – Dec 2012 |
| 💰 Total Revenue | **$6.74 Billion** |
| 📊 Avg Weekly Sales | $15,981 per store-dept |
| 🎉 Holiday Sales Boost | **+7.1%** vs non-holiday weeks |

---

## 🏆 Top Performing Stores

| Rank | Store | Total Sales |
|------|-------|------------|
| 1 | Store 20 | $301.4M |
| 2 | Store 4  | $299.5M |
| 3 | Store 14 | $288.9M |
| 4 | Store 13 | $286.5M |
| 5 | Store 2  | $275.4M |

---

## 📅 Year-over-Year Sales

| Year | Total Sales | Growth |
|------|------------|--------|
| 2010 | $2.29B | — |
| 2011 | $2.45B | +6.97% |
| 2012 | $2.00B | (partial year) |

---

## 🗂️ Top 5 Departments by Revenue

| Rank | Dept | Total Sales |
|------|------|------------|
| 1 | Dept 92 | $483.9M |
| 2 | Dept 95 | $449.3M |
| 3 | Dept 38 | $393.1M |
| 4 | Dept 72 | $305.7M |
| 5 | Dept 90 | $291.1M |

---

## 🔧 Tech Stack

- **Python 3.x** — Data analysis & EDA
- **pandas** — Data wrangling
- **matplotlib / seaborn** — Charts & plots
- **Tableau Desktop** — Interactive dashboard (`.twbx`)

---

## 🚀 Getting Started

### 1. Clone the repository
```bash
git clone https://github.com/AmartyaBargah28/us-regional-sales.git
cd us-regional-sales
```

### 2. Install dependencies
```bash
pip install -r requirements.txt
```

### 3. Run the analysis
```bash
python analysis.py
```

### 4. Open the Tableau workbook
Open `US_REGIONAL_SALES_DATA.twbx` in [Tableau Desktop](https://www.tableau.com/products/desktop) or upload to [Tableau Public](https://public.tableau.com/) (free).

---

## 📊 Dataset Columns

| Column | Type | Description |
|--------|------|-------------|
| `Store` | int | Store ID (1–45) |
| `Dept` | int | Department ID (1–99) |
| `Date` | string | Week start date (DD/MM/YYYY) |
| `Weekly_Sales` | float | Revenue for that store-dept-week |
| `IsHoliday` | bool | Whether the week includes a major holiday |

---

## 💡 Analysis Highlights

- **Holiday weeks** generate on average **7.1% more revenue** than regular weeks
- **Store 20** is the #1 performer with over $301M in total sales
- **Department 92** alone contributed nearly **$484M** across all stores
- Sales grew **6.97% YoY** from 2010 to 2011

---

## 📜 License

This project uses publicly available retail data for educational and portfolio purposes.

---

## 🙋 About

Built as a data analysis and visualization portfolio project.  
Feel free to fork, explore, and build on this analysis!

[![GitHub](https://img.shields.io/badge/GitHub-Portfolio-black?logo=github)](https://github.com/AmartyaBargah28)
