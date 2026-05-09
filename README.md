# 🛒 Retail Sales Performance Analysis
### Which products, regions, and segments drive profit — and where are we losing money?

> **Portfolio Project** | Business Analyst / Data Analyst / BI Analyst  
> **Tools:** Python · SQL · Excel · Power BI  
> **Dataset:** Sample Superstore | 9,994 orders | US Retail

---

## 📊 Analysis Overview

![Superstore Analysis Charts](superstore_analysis_charts.png)

---

## 📌 Business Context

A US-based retail company wants to understand what's driving profit and what's causing losses across their product categories, regions, and customer segments — so they can make smarter pricing and discount decisions.

**Core question:** *Where is the business making money, where is it losing money, and what should we do about it?*

---

## 🔍 Key Findings

| # | Finding | Stat |
|---|---------|------|
| 1 | **Technology** is the most profitable category | **17.4% margin**, $145K profit |
| 2 | **Furniture (Tables)** is losing money | **-$17,725** loss |
| 3 | **Heavy discounts kill profit** | 31%+ discount = avg -$156 profit per order |
| 4 | **West region** leads in profit | $108K vs Central's $39K |
| 5 | **19.4% of all orders are loss-making** | 1,936 out of 9,994 orders |

---

## 💡 Business Recommendations

| # | Recommendation | Based On |
|---|----------------|----------|
| 01 | **Cap discounts at 20%** — implement approval policy above this threshold | 31%+ discounts consistently generate losses |
| 02 | **Review Furniture strategy** — reprice or discontinue Tables sub-category | Tables losing $17K despite $207K in sales |
| 03 | **Invest more in Technology** — expand range and marketing | Highest margin at 17.4% |
| 04 | **Investigate Central region** — lowest profit despite high order volume | $39K profit vs West's $108K |

---

## 📁 Project Files

| File | Description |
|------|-------------|
| `superstore_analysis.py` | Python EDA — cleaning, analysis, visualizations |
| `superstore_sql_analysis.sql` | 10 SQL business queries |
| `superstore_summary.csv` | Aggregated data for Power BI |
| `superstore_clean.csv` | Clean dataset |
| `superstore_analysis_charts.png` | 6-chart analysis overview |

---

## 🛠️ Tools Used

| Tool | Purpose |
|------|---------|
| **Python** (pandas, matplotlib, seaborn) | EDA, cleaning, visualization |
| **SQL** | 10 business queries |
| **Excel** | Executive summary, pivot tables |
| **Power BI** | Interactive dashboard |

---

## 🚀 How to Run

```bash
git clone https://github.com/hoanggialac/retail-sales-performance
cd retail-sales-performance
pip install pandas numpy matplotlib seaborn
python superstore_analysis.py
```

---

## 📚 Data Source

[Sample Superstore Dataset](https://www.kaggle.com/datasets/vivek468/superstore-dataset-final) · Tableau Sample Data

---

*Made by Gia Lac Hoang · [LinkedIn](https://linkedin.com/in/gia-lac-hoang-a38704312) · [GitHub](https://github.com/hoanggialac)*
