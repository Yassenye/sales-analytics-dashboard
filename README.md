# 📊 Sales Analytics Dashboard

> End-to-end sales analytics pipeline with forecasting, segmentation, and interactive dashboards.

![Python](https://img.shields.io/badge/Python-3.11+-blue?style=flat-square&logo=python)
![No Dependencies](https://img.shields.io/badge/Dependencies-Zero-green?style=flat-square)
![License](https://img.shields.io/badge/License-MIT-orange?style=flat-square)

---

## 📌 What It Does

- **Generates** realistic 12-month sales dataset (4,000+ transactions) with seasonality
- **Analyzes** revenue, profit, and margin across products, regions, channels, and segments
- **Detects** month-over-month trends and growth patterns
- **Forecasts** next 3 months using seasonal linear regression
- **Visualizes** everything in a beautiful, interactive HTML dashboard

---

## 🚀 Quick Start

```bash
git clone https://github.com/Yassenye/sales-analytics-dashboard
cd sales-analytics-dashboard

# Step 1: Run analysis
python analyzer.py

# Step 2: Generate dashboard
python dashboard.py

# Step 3: Open in browser
# → reports/dashboard.html
```

---

## 📁 Project Structure

```
sales-analytics-dashboard/
│
├── analyzer.py            # Data generation + analysis engine + forecasting
├── dashboard.py           # Interactive HTML dashboard generator
├── requirements.txt       # Zero dependencies (stdlib only)
│
├── data/
│   ├── sales_data.csv     # Raw transactions (auto-generated)
│   └── analysis.json      # Aggregated analysis (auto-generated)
│
└── reports/
    ├── sales_report_YYYY-MM-DD.md   # Executive Markdown report
    └── dashboard.html               # Interactive visual dashboard
```

---

## 📊 Dashboard Features

| Section | Insight |
|---------|---------|
| **KPI Cards** | Revenue, Profit, Orders, AOV, Margin, MoM Growth |
| **Revenue Trend** | 12-month line chart with profit overlay + 3-month forecast |
| **Category Breakdown** | Donut chart by product category |
| **Regional Analysis** | Horizontal bar chart by region |
| **Channel Performance** | Bar chart: Online, Marketplace, Direct, Retail |
| **Customer Segments** | Polar area: Enterprise, SMB, Consumer, Education |
| **Top Products** | Ranked table by revenue with profit and units |
| **Weekday Patterns** | Revenue distribution across days of week |
| **MoM Growth** | Bar chart showing monthly growth % (green/red) |
| **3-Month Forecast** | Projected revenue with seasonal adjustment |

---

## ⚙️ Use With Your Own Data

Replace the data generator with your real CSV:

```python
import csv

with open("your_sales_data.csv") as f:
    records = list(csv.DictReader(f))

# Make sure your CSV has these columns:
# date, product, category, region, channel, segment,
# qty, revenue, cost, profit
```

---

## 🔮 Forecasting Method

Uses **seasonal linear regression**:
1. Fits a linear trend to monthly revenue
2. Applies seasonal multipliers (Q4 peak, summer dip)
3. Projects 3 months forward with confidence bounds

---

## 🛠️ Tech Stack

| Tool | Purpose |
|------|---------|
| Python stdlib | Data generation, analysis, CSV, JSON |
| Chart.js 4.4 | 8 interactive chart types |
| DM Sans (Google Fonts) | Clean, professional typography |
| Linear Regression | Revenue forecasting |

---

## 💡 Business Applications

- **E-commerce**: Monthly performance reviews
- **Retail**: Regional sales comparison
- **SaaS**: Revenue and churn analysis
- **Consulting**: Client-ready sales reports

---

## ⚠️ Disclaimer

Sample data is synthetically generated for demonstration purposes.

---

## 📄 License

MIT — free to use and adapt.
