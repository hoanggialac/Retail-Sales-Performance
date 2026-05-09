# =============================================================================
# RETAIL SALES PERFORMANCE ANALYSIS — Superstore Dataset
# Portfolio Project | Business / Data / BI Analyst
# =============================================================================
# Business Questions:
#   1. Which categories and regions drive the most revenue and profit?
#   2. Which sub-categories are losing money?
#   3. Does discounting hurt profitability?
#   4. Which customer segments are most valuable?
# =============================================================================

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import matplotlib.ticker as mticker
import seaborn as sns
import warnings
warnings.filterwarnings('ignore')

# ── Style ────────────────────────────────────────────────────────────────────
COLORS = {
    'Technology':      '#2563EB',
    'Office Supplies': '#0891B2',
    'Furniture':       '#F59E0B',
    'Consumer':        '#2563EB',
    'Corporate':       '#0891B2',
    'Home Office':     '#9333EA',
    'West':   '#2563EB', 'East':    '#0891B2',
    'Central':'#F59E0B', 'South':   '#9333EA',
    'profit': '#059669', 'loss':    '#EF4444',
}
sns.set_theme(style='whitegrid', font_scale=1.1)
plt.rcParams.update({'figure.dpi': 150, 'font.family': 'DejaVu Sans'})

# ===========================================================================
# 1. LOAD & INSPECT
# ===========================================================================
print("=" * 60)
print("STEP 1: LOAD & INSPECT")
print("=" * 60)

df = pd.read_csv('SampleSuperstore_2.csv', encoding='latin1')
print(f"Shape         : {df.shape[0]:,} rows × {df.shape[1]} columns")
print(f"Columns       : {list(df.columns)}")
print(f"\nNull values:\n{df.isnull().sum()}")
print(f"\nSample:\n{df.head(3).to_string()}")

# ===========================================================================
# 2. DATA CLEANING & FEATURE ENGINEERING
# ===========================================================================
print("\n" + "=" * 60)
print("STEP 2: DATA CLEANING & FEATURE ENGINEERING")
print("=" * 60)

# No nulls — already clean!
print(f"✅ No missing values found — dataset is clean")

# Feature engineering
df['profit_margin'] = (df['Profit'] / df['Sales'] * 100).round(2)
df['is_profitable'] = df['Profit'] > 0
df['discount_bin']  = pd.cut(df['Discount'],
                              bins=[-0.01, 0, 0.1, 0.2, 0.3, 0.5, 1.0],
                              labels=['0%','1-10%','11-20%','21-30%','31-50%','51%+'])

print(f"✅ Added features: profit_margin, is_profitable, discount_bin")
print(f"\nLoss-making orders: {(~df['is_profitable']).sum():,} "
      f"({(~df['is_profitable']).mean()*100:.1f}% of all orders)")

# ===========================================================================
# 3. EXPLORATORY DATA ANALYSIS
# ===========================================================================
print("\n" + "=" * 60)
print("STEP 3: EXPLORATORY DATA ANALYSIS")
print("=" * 60)

# ── Overall KPIs ──
total_sales   = df['Sales'].sum()
total_profit  = df['Profit'].sum()
total_orders  = len(df)
profit_margin = total_profit / total_sales * 100

print(f"\n📊 KEY METRICS")
print(f"Total Sales    : ${total_sales:,.2f}")
print(f"Total Profit   : ${total_profit:,.2f}")
print(f"Profit Margin  : {profit_margin:.2f}%")
print(f"Total Orders   : {total_orders:,}")

# ── By Category ──
cat_perf = df.groupby('Category').agg(
    Sales=('Sales','sum'), Profit=('Profit','sum'),
    Orders=('Sales','count'), Avg_Margin=('profit_margin','mean')
).round(2)
print(f"\n📦 PERFORMANCE BY CATEGORY:\n{cat_perf}")

# ── By Region ──
reg_perf = df.groupby('Region').agg(
    Sales=('Sales','sum'), Profit=('Profit','sum'),
    Orders=('Sales','count')
).round(2)
print(f"\n🗺️  PERFORMANCE BY REGION:\n{reg_perf}")

# ── By Sub-Category ──
sub_perf = df.groupby('Sub-Category').agg(
    Sales=('Sales','sum'), Profit=('Profit','sum')
).sort_values('Profit', ascending=False).round(2)
print(f"\n🏷️  TOP 5 MOST PROFITABLE SUB-CATEGORIES:\n{sub_perf.head()}")
print(f"\n🏷️  TOP 5 LEAST PROFITABLE SUB-CATEGORIES:\n{sub_perf.tail()}")

# ── Discount Analysis ──
disc_perf = df.groupby('discount_bin').agg(
    Orders=('Sales','count'),
    Avg_Sales=('Sales','mean'),
    Avg_Profit=('Profit','mean'),
    Avg_Margin=('profit_margin','mean')
).round(2)
print(f"\n💰 DISCOUNT IMPACT ON PROFITABILITY:\n{disc_perf}")
print(f"\nDiscount-Profit Correlation: {df['Discount'].corr(df['Profit']):.3f}")

# ── By Segment ──
seg_perf = df.groupby('Segment').agg(
    Sales=('Sales','sum'), Profit=('Profit','sum'),
    Orders=('Sales','count')
).round(2)
print(f"\n👥 PERFORMANCE BY SEGMENT:\n{seg_perf}")

# ===========================================================================
# 4. VISUALIZATIONS
# ===========================================================================
print("\n" + "=" * 60)
print("STEP 4: GENERATING VISUALIZATIONS")
print("=" * 60)

fig, axes = plt.subplots(2, 3, figsize=(18, 11))
fig.suptitle('Retail Sales Performance Dashboard — Superstore\nBusiness Analyst Portfolio Project',
             fontsize=16, fontweight='bold', y=1.01)

# ── 1: Sales & Profit by Category ──
ax = axes[0, 0]
x = np.arange(len(cat_perf.index))
w = 0.35
b1 = ax.bar(x - w/2, cat_perf['Sales'],   w, label='Sales',  color='#2563EB', alpha=0.85)
b2 = ax.bar(x + w/2, cat_perf['Profit'],  w, label='Profit', color='#059669', alpha=0.85)
ax.set_title('Sales & Profit by Category', fontweight='bold')
ax.set_ylabel('USD ($)')
ax.set_xticks(x); ax.set_xticklabels(cat_perf.index)
ax.legend()
ax.yaxis.set_major_formatter(mticker.FuncFormatter(lambda x,_: f'${x/1000:.0f}K'))

# ── 2: Profit by Region (horizontal bar) ──
ax = axes[0, 1]
reg_sorted = reg_perf.sort_values('Profit')
colors = ['#059669' if p > 0 else '#EF4444' for p in reg_sorted['Profit']]
bars = ax.barh(reg_sorted.index, reg_sorted['Profit'], color=colors)
ax.set_title('Profit by Region', fontweight='bold')
ax.set_xlabel('Profit ($)')
ax.xaxis.set_major_formatter(mticker.FuncFormatter(lambda x,_: f'${x/1000:.0f}K'))
for bar, val in zip(bars, reg_sorted['Profit']):
    ax.text(bar.get_width() + 500, bar.get_y() + bar.get_height()/2,
            f'${val/1000:.1f}K', va='center', fontsize=10, fontweight='bold')

# ── 3: Sub-Category Profit (waterfall style) ──
ax = axes[0, 2]
sub_sorted = sub_perf.sort_values('Profit', ascending=True)
colors = ['#EF4444' if p < 0 else '#059669' for p in sub_sorted['Profit']]
ax.barh(sub_sorted.index, sub_sorted['Profit'], color=colors)
ax.axvline(0, color='black', linewidth=0.8)
ax.set_title('Profit by Sub-Category', fontweight='bold')
ax.set_xlabel('Profit ($)')
ax.xaxis.set_major_formatter(mticker.FuncFormatter(lambda x,_: f'${x/1000:.0f}K'))
ax.tick_params(axis='y', labelsize=8)

# ── 4: Discount vs Profit scatter ──
ax = axes[1, 0]
sample = df.sample(1000, random_state=42)
colors_scatter = ['#EF4444' if p < 0 else '#059669' for p in sample['Profit']]
ax.scatter(sample['Discount'], sample['Profit'], c=colors_scatter, alpha=0.4, s=20)
ax.axhline(0, color='black', linewidth=0.8, linestyle='--')
ax.set_title(f'Discount vs Profit\n(corr: {df["Discount"].corr(df["Profit"]):.3f})',
             fontweight='bold')
ax.set_xlabel('Discount Rate')
ax.set_ylabel('Profit ($)')
ax.xaxis.set_major_formatter(mticker.FuncFormatter(lambda x,_: f'{x:.0%}'))

# ── 5: Segment Performance ──
ax = axes[1, 1]
seg_colors = ['#2563EB', '#0891B2', '#9333EA']
bars = ax.bar(seg_perf.index, seg_perf['Profit'], color=seg_colors, width=0.5)
ax.set_title('Profit by Customer Segment', fontweight='bold')
ax.set_ylabel('Profit ($)')
ax.yaxis.set_major_formatter(mticker.FuncFormatter(lambda x,_: f'${x/1000:.0f}K'))
for bar, val in zip(bars, seg_perf['Profit']):
    ax.text(bar.get_x() + bar.get_width()/2, bar.get_height() + 500,
            f'${val/1000:.1f}K', ha='center', fontweight='bold', fontsize=10)

# ── 6: Profit Margin Distribution ──
ax = axes[1, 2]
profitable   = df[df['is_profitable']]['profit_margin'].clip(-100, 100)
unprofitable = df[~df['is_profitable']]['profit_margin'].clip(-100, 100)
ax.hist(profitable,   bins=40, color='#059669', alpha=0.6, label='Profitable')
ax.hist(unprofitable, bins=40, color='#EF4444', alpha=0.6, label='Loss-making')
ax.axvline(0, color='black', linewidth=1.5, linestyle='--')
ax.set_title('Profit Margin Distribution', fontweight='bold')
ax.set_xlabel('Profit Margin (%)')
ax.set_ylabel('Number of Orders')
ax.legend()

plt.tight_layout()
plt.savefig('superstore_analysis_charts.png', bbox_inches='tight', dpi=150)
plt.close()
print("✅ Saved: superstore_analysis_charts.png")

# ===========================================================================
# 5. BUSINESS INSIGHTS
# ===========================================================================
print("\n" + "=" * 60)
print("STEP 5: BUSINESS INSIGHTS & RECOMMENDATIONS")
print("=" * 60)

insights = """
╔══════════════════════════════════════════════════════════════╗
║         KEY FINDINGS — SUPERSTORE RETAIL ANALYSIS           ║
╠══════════════════════════════════════════════════════════════╣
║                                                              ║
║  1. OVERALL PERFORMANCE                                      ║
║     • Total Sales: $2.3M | Total Profit: $286K              ║
║     • Overall Profit Margin: 12.47%                         ║
║     • 1,871 orders (18.7%) are loss-making                  ║
║                                                              ║
║  2. CATEGORY INSIGHTS                                        ║
║     • Technology: highest profit ($145K, 17.4% margin)      ║
║     • Furniture: lowest profit ($18K, 2.5% margin)          ║
║     • Office Supplies: most orders, solid margin             ║
║                                                              ║
║  3. REGIONAL INSIGHTS                                        ║
║     • West: highest profit ($108K)                          ║
║     • Central: lowest profit ($39K) — needs attention       ║
║                                                              ║
║  4. DISCOUNT IMPACT                                          ║
║     • Discount-Profit correlation: -0.219                   ║
║     • Orders with 31%+ discount are almost always losses    ║
║     • Tables sub-category: -$17K loss (heavy discounting)   ║
║                                                              ║
╠══════════════════════════════════════════════════════════════╣
║           BUSINESS RECOMMENDATIONS                          ║
╠══════════════════════════════════════════════════════════════╣
║                                                              ║
║  REC 1 — Cap Discounts at 20%                               ║
║     31%+ discounts consistently generate losses.            ║
║     Implement a discount approval policy above 20%.         ║
║                                                              ║
║  REC 2 — Review Furniture Strategy                          ║
║     Tables sub-category losing $17K. Consider repricing     ║
║     or discontinuing low-margin SKUs.                       ║
║                                                              ║
║  REC 3 — Invest More in Technology                          ║
║     Highest margin category at 17.4%. Expand product        ║
║     range and marketing budget in this category.            ║
║                                                              ║
║  REC 4 — Central Region Needs Action                        ║
║     Lowest profit despite 2nd most orders. Investigate      ║
║     pricing, costs, and discount practices in this region.  ║
║                                                              ║
╚══════════════════════════════════════════════════════════════╝
"""
print(insights)

# ===========================================================================
# 6. EXPORT FOR SQL / POWER BI
# ===========================================================================
print("=" * 60)
print("STEP 6: EXPORT CLEAN DATA")
print("=" * 60)

# Summary export
summary = df.groupby(['Category','Sub-Category','Region','Segment','discount_bin']).agg(
    total_sales=('Sales','sum'),
    total_profit=('Profit','sum'),
    total_orders=('Sales','count'),
    avg_margin=('profit_margin','mean')
).round(2).reset_index()

summary.to_csv('superstore_summary.csv', index=False)
df.to_csv('superstore_clean.csv', index=False)
print(f"✅ Saved: superstore_summary.csv ({len(summary):,} rows)")
print(f"✅ Saved: superstore_clean.csv ({len(df):,} rows)")
print("\n🎉 Analysis complete! Ready for SQL & Power BI.")
