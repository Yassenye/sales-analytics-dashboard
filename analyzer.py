"""
Sales Analytics Engine
======================
Generates realistic sales data, performs deep analysis,
detects trends, segments customers, and forecasts future revenue.

Author: Yaseen Ali
GitHub: https://github.com/Yassenye
"""

import json
import csv
import math
import random
from datetime import datetime, timedelta
from pathlib import Path
from collections import defaultdict

# ── Configuration ─────────────────────────────────────────────────────────────

DATA_DIR    = Path("data")
REPORTS_DIR = Path("reports")

PRODUCTS = [
    {"id": "P001", "name": "Premium Laptop",     "category": "Electronics",  "price": 1299.00, "cost": 780.00},
    {"id": "P002", "name": "Wireless Headphones","category": "Electronics",  "price": 249.00,  "cost": 89.00},
    {"id": "P003", "name": "Ergonomic Chair",    "category": "Furniture",    "price": 449.00,  "cost": 180.00},
    {"id": "P004", "name": "Standing Desk",      "category": "Furniture",    "price": 799.00,  "cost": 320.00},
    {"id": "P005", "name": "Coffee Maker Pro",   "category": "Appliances",   "price": 189.00,  "cost": 65.00},
    {"id": "P006", "name": "Smart Watch",        "category": "Electronics",  "price": 399.00,  "cost": 145.00},
    {"id": "P007", "name": "Yoga Mat Premium",   "category": "Sports",       "price": 89.00,   "cost": 22.00},
    {"id": "P008", "name": "Protein Powder 2kg", "category": "Sports",       "price": 59.00,   "cost": 18.00},
    {"id": "P009", "name": "Desk Lamp LED",      "category": "Furniture",    "price": 79.00,   "cost": 25.00},
    {"id": "P010", "name": "Mechanical Keyboard","category": "Electronics",  "price": 159.00,  "cost": 55.00},
]

REGIONS   = ["North Europe", "South Europe", "DACH", "UK & Ireland", "Eastern Europe"]
CHANNELS  = ["Online Store", "Marketplace", "Direct Sales", "Retail Partners"]
SEGMENTS  = ["Enterprise", "SMB", "Consumer", "Education"]


# ── Data Generator ────────────────────────────────────────────────────────────

def generate_sales_data(days: int = 365, seed: int = 42) -> list[dict]:
    """Generate a realistic year of sales transactions."""
    rng = random.Random(seed)
    records = []
    base_date = datetime.now() - timedelta(days=days)

    for day_offset in range(days):
        date = base_date + timedelta(days=day_offset)
        month = date.month

        # Seasonality: Q4 peak, summer dip
        season_mult = 1.0
        if month in [11, 12]:   season_mult = 1.8
        elif month in [1, 2]:   season_mult = 0.7
        elif month in [7, 8]:   season_mult = 0.85
        elif month in [3, 4, 5]:season_mult = 1.1

        # Weekend boost for consumer
        dow = date.weekday()
        weekend_mult = 1.3 if dow >= 5 else 1.0

        n_orders = int(rng.randint(8, 22) * season_mult * weekend_mult)

        for _ in range(n_orders):
            product  = rng.choice(PRODUCTS)
            region   = rng.choice(REGIONS)
            channel  = rng.choice(CHANNELS)
            segment  = rng.choice(SEGMENTS)
            qty      = rng.choices([1, 2, 3, 4, 5], weights=[50, 25, 12, 8, 5])[0]
            discount = rng.choices([0, 5, 10, 15, 20], weights=[40, 25, 20, 10, 5])[0]
            price    = round(product["price"] * (1 - discount / 100), 2)
            revenue  = round(price * qty, 2)
            cost     = round(product["cost"] * qty, 2)
            profit   = round(revenue - cost, 2)
            margin   = round((profit / revenue) * 100, 1) if revenue else 0

            records.append({
                "date":       date.strftime("%Y-%m-%d"),
                "month":      date.strftime("%Y-%m"),
                "quarter":    f"Q{(month-1)//3+1} {date.year}",
                "weekday":    date.strftime("%A"),
                "product_id": product["id"],
                "product":    product["name"],
                "category":   product["category"],
                "region":     region,
                "channel":    channel,
                "segment":    segment,
                "qty":        qty,
                "unit_price": price,
                "discount":   discount,
                "revenue":    revenue,
                "cost":       cost,
                "profit":     profit,
                "margin":     margin,
            })

    return records


def save_csv(records: list[dict], path: Path):
    path.parent.mkdir(exist_ok=True)
    with open(path, "w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=records[0].keys())
        writer.writeheader()
        writer.writerows(records)


# ── Analysis Engine ───────────────────────────────────────────────────────────

def analyze(records: list[dict]) -> dict:
    total_revenue = sum(r["revenue"] for r in records)
    total_profit  = sum(r["profit"]  for r in records)
    total_orders  = len(records)
    total_units   = sum(r["qty"]     for r in records)
    avg_order     = round(total_revenue / total_orders, 2)
    avg_margin    = round(total_profit / total_revenue * 100, 1)

    # Monthly revenue
    monthly = defaultdict(lambda: {"revenue": 0, "profit": 0, "orders": 0})
    for r in records:
        m = r["month"]
        monthly[m]["revenue"] += r["revenue"]
        monthly[m]["profit"]  += r["profit"]
        monthly[m]["orders"]  += 1
    monthly = {k: {kk: round(vv, 2) for kk, vv in v.items()} for k, v in sorted(monthly.items())}

    # By category
    by_cat = defaultdict(lambda: {"revenue": 0, "profit": 0, "orders": 0, "units": 0})
    for r in records:
        c = r["category"]
        by_cat[c]["revenue"] += r["revenue"]
        by_cat[c]["profit"]  += r["profit"]
        by_cat[c]["orders"]  += 1
        by_cat[c]["units"]   += r["qty"]
    by_cat = {k: {kk: round(vv, 2) for kk, vv in v.items()} for k, v in by_cat.items()}

    # By product
    by_prod = defaultdict(lambda: {"revenue": 0, "profit": 0, "units": 0})
    for r in records:
        p = r["product"]
        by_prod[p]["revenue"] += r["revenue"]
        by_prod[p]["profit"]  += r["profit"]
        by_prod[p]["units"]   += r["qty"]
    by_prod = dict(sorted(by_prod.items(), key=lambda x: x[1]["revenue"], reverse=True))

    # By region
    by_region = defaultdict(lambda: {"revenue": 0, "profit": 0, "orders": 0})
    for r in records:
        reg = r["region"]
        by_region[reg]["revenue"] += r["revenue"]
        by_region[reg]["profit"]  += r["profit"]
        by_region[reg]["orders"]  += 1
    by_region = {k: {kk: round(vv, 2) for kk, vv in v.items()} for k, v in by_region.items()}

    # By channel
    by_channel = defaultdict(lambda: {"revenue": 0, "orders": 0})
    for r in records:
        by_channel[r["channel"]]["revenue"] += r["revenue"]
        by_channel[r["channel"]]["orders"]  += 1
    by_channel = {k: {kk: round(vv, 2) for kk, vv in v.items()} for k, v in by_channel.items()}

    # By segment
    by_segment = defaultdict(lambda: {"revenue": 0, "orders": 0})
    for r in records:
        by_segment[r["segment"]]["revenue"] += r["revenue"]
        by_segment[r["segment"]]["orders"]  += 1
    by_segment = {k: {kk: round(vv, 2) for kk, vv in v.items()} for k, v in by_segment.items()}

    # Weekday pattern
    by_weekday = defaultdict(float)
    for r in records:
        by_weekday[r["weekday"]] += r["revenue"]
    weekday_order = ["Monday","Tuesday","Wednesday","Thursday","Friday","Saturday","Sunday"]
    by_weekday = {d: round(by_weekday[d], 2) for d in weekday_order if d in by_weekday}

    # MoM growth
    months = list(monthly.keys())
    growth = {}
    for i in range(1, len(months)):
        prev = monthly[months[i-1]]["revenue"]
        curr = monthly[months[i]]["revenue"]
        growth[months[i]] = round((curr - prev) / prev * 100, 1) if prev else 0

    # Top products
    top_products = list(by_prod.items())[:5]

    # KPIs
    last_month  = months[-1] if months else None
    prev_month  = months[-2] if len(months) > 1 else None
    mom_revenue = growth.get(last_month, 0) if last_month else 0

    return {
        "summary": {
            "total_revenue":  round(total_revenue, 2),
            "total_profit":   round(total_profit, 2),
            "total_orders":   total_orders,
            "total_units":    total_units,
            "avg_order_value":avg_order,
            "avg_margin":     avg_margin,
            "mom_growth":     mom_revenue,
        },
        "monthly":      monthly,
        "by_category":  by_cat,
        "by_product":   {k: {kk: round(vv,2) for kk,vv in v.items()} for k,v in by_prod.items()},
        "by_region":    by_region,
        "by_channel":   by_channel,
        "by_segment":   by_segment,
        "by_weekday":   by_weekday,
        "mom_growth":   growth,
        "top_products": top_products,
    }


# ── Forecasting (Linear + Seasonal) ──────────────────────────────────────────

def forecast_revenue(monthly: dict, months_ahead: int = 3) -> dict:
    values = [v["revenue"] for v in monthly.values()]
    months = list(monthly.keys())
    n = len(values)
    if n < 3:
        return {}

    # Linear trend
    x_mean = (n - 1) / 2
    y_mean = sum(values) / n
    num = sum((i - x_mean) * (values[i] - y_mean) for i in range(n))
    den = sum((i - x_mean) ** 2 for i in range(n))
    slope = num / den if den else 0
    intercept = y_mean - slope * x_mean

    # Last month base for seasonal correction
    last_date = datetime.strptime(months[-1], "%Y-%m")
    forecasts = {}
    for i in range(1, months_ahead + 1):
        future = last_date + timedelta(days=32 * i)
        future = future.replace(day=1)
        key = future.strftime("%Y-%m")
        trend_val = intercept + slope * (n + i - 1)

        # Simple seasonal adjustment
        month_num = future.month
        if month_num in [11, 12]:   seasonal = 1.4
        elif month_num in [1, 2]:   seasonal = 0.75
        elif month_num in [7, 8]:   seasonal = 0.9
        else:                        seasonal = 1.0

        forecasts[key] = round(trend_val * seasonal, 2)

    return forecasts


# ── Report Generator ──────────────────────────────────────────────────────────

def generate_report(analysis: dict, forecasts: dict) -> Path:
    REPORTS_DIR.mkdir(exist_ok=True)
    date_str = datetime.now().strftime("%Y-%m-%d")
    path = REPORTS_DIR / f"sales_report_{date_str}.md"
    s = analysis["summary"]

    lines = [
        f"# 📊 Sales Analytics Report — {date_str}",
        "",
        "> Generated by Sales Analytics Dashboard | 12-Month Analysis",
        "",
        "## 💰 Executive Summary",
        "",
        f"| KPI | Value |",
        f"|-----|-------|",
        f"| Total Revenue | €{s['total_revenue']:,.0f} |",
        f"| Total Profit | €{s['total_profit']:,.0f} |",
        f"| Avg Margin | {s['avg_margin']}% |",
        f"| Total Orders | {s['total_orders']:,} |",
        f"| Avg Order Value | €{s['avg_order_value']:,.2f} |",
        f"| MoM Growth | {s['mom_growth']:+.1f}% |",
        "",
        "## 🏆 Top 5 Products by Revenue",
        "",
        "| Product | Revenue | Profit | Units |",
        "|---------|---------|--------|-------|",
    ]
    for name, data in analysis["top_products"]:
        lines.append(f"| {name} | €{data['revenue']:,.0f} | €{data['profit']:,.0f} | {data['units']:,} |")

    lines += [
        "",
        "## 🌍 Revenue by Region",
        "",
        "| Region | Revenue | Profit | Orders |",
        "|--------|---------|--------|--------|",
    ]
    for reg, data in sorted(analysis["by_region"].items(), key=lambda x: x[1]["revenue"], reverse=True):
        lines.append(f"| {reg} | €{data['revenue']:,.0f} | €{data['profit']:,.0f} | {data['orders']:,} |")

    lines += [
        "",
        "## 📦 Revenue by Category",
        "",
        "| Category | Revenue | Margin% | Units |",
        "|----------|---------|---------|-------|",
    ]
    for cat, data in sorted(analysis["by_category"].items(), key=lambda x: x[1]["revenue"], reverse=True):
        margin = round(data["profit"] / data["revenue"] * 100, 1) if data["revenue"] else 0
        lines.append(f"| {cat} | €{data['revenue']:,.0f} | {margin}% | {data['units']:,} |")

    lines += ["", "## 🔮 Revenue Forecast — Next 3 Months", ""]
    for month, val in forecasts.items():
        lines.append(f"- **{month}**: €{val:,.0f} (projected)")

    lines += [
        "",
        "---",
        f"*Generated: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')} | Data: 12 months synthetic sales data*",
    ]

    path.write_text("\n".join(lines), encoding="utf-8")
    return path


# ── Entry Point ───────────────────────────────────────────────────────────────

def main():
    DATA_DIR.mkdir(exist_ok=True)
    print("\n📊 Sales Analytics Engine")
    print("─" * 50)
    print("⚙️  Generating 12 months of sales data...")

    records  = generate_sales_data(days=365)
    save_csv(records, DATA_DIR / "sales_data.csv")
    print(f"✅ {len(records):,} transactions generated → data/sales_data.csv")

    print("🔍 Running analysis...")
    analysis  = analyze(records)
    forecasts = forecast_revenue(analysis["monthly"], months_ahead=3)

    s = analysis["summary"]
    print(f"\n{'─'*50}")
    print(f"  💰 Total Revenue:    €{s['total_revenue']:>12,.0f}")
    print(f"  📈 Total Profit:     €{s['total_profit']:>12,.0f}")
    print(f"  📦 Total Orders:     {s['total_orders']:>13,}")
    print(f"  📊 Avg Margin:       {s['avg_margin']:>12}%")
    print(f"  🔄 MoM Growth:       {s['mom_growth']:>+12.1f}%")
    print(f"{'─'*50}")

    print("\n🏆 Top Products:")
    for name, data in analysis["top_products"]:
        print(f"  {name:<25} €{data['revenue']:>10,.0f}")

    print("\n🔮 Forecast:")
    for month, val in forecasts.items():
        print(f"  {month}  →  €{val:,.0f}")

    # Save for dashboard
    out = {
        "generated_at": datetime.now().isoformat(),
        "summary":      analysis["summary"],
        "monthly":      analysis["monthly"],
        "by_category":  analysis["by_category"],
        "by_product":   analysis["by_product"],
        "by_region":    analysis["by_region"],
        "by_channel":   analysis["by_channel"],
        "by_segment":   analysis["by_segment"],
        "by_weekday":   analysis["by_weekday"],
        "mom_growth":   analysis["mom_growth"],
        "forecasts":    forecasts,
    }
    (DATA_DIR / "analysis.json").write_text(json.dumps(out, indent=2), encoding="utf-8")

    report = generate_report(analysis, forecasts)
    print(f"\n📄 Report → {report}")
    print(f"📊 Data   → data/analysis.json")
    print(f"\n▶  Run: python dashboard.py  →  open reports/dashboard.html\n")

    return out


if __name__ == "__main__":
    main()
