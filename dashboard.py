"""
Sales Dashboard Generator
=========================
Builds a stunning interactive HTML dashboard from analysis.json
"""

import json
from pathlib import Path
from datetime import datetime

DATA_FILE      = Path("data/analysis.json")
DASHBOARD_FILE = Path("reports/dashboard.html")


def build(data: dict):
    dj = json.dumps(data)
    dt = datetime.now().strftime("%Y-%m-%d %H:%M")
    s  = data["summary"]

    html = f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>Sales Analytics Dashboard</title>
<script src="https://cdnjs.cloudflare.com/ajax/libs/Chart.js/4.4.0/chart.umd.min.js"></script>
<style>
@import url('https://fonts.googleapis.com/css2?family=DM+Sans:wght@300;400;500;600;700&display=swap');
:root{{
  --bg:#f0f2f8;--card:#fff;--dark:#1a1f36;--dark2:#2d3561;
  --text:#1a1f36;--muted:#6b7280;--border:#e5e7eb;
  --green:#059669;--red:#dc2626;--blue:#2563eb;
  --purple:#7c3aed;--orange:#d97706;--teal:#0891b2;
  --green-bg:#ecfdf5;--red-bg:#fef2f2;--blue-bg:#eff6ff;--purple-bg:#f5f3ff;
}}
*{{margin:0;padding:0;box-sizing:border-box}}
body{{background:var(--bg);color:var(--text);font-family:'DM Sans',sans-serif;min-height:100vh}}
.topbar{{background:linear-gradient(135deg,var(--dark2),var(--dark));color:#fff;padding:20px 28px;display:flex;align-items:center;justify-content:space-between;flex-wrap:wrap;gap:10px}}
.topbar h1{{font-size:1.3rem;font-weight:700;display:flex;align-items:center;gap:10px}}
.topbar .meta{{font-size:0.75rem;opacity:.7}}
.badge{{padding:3px 12px;border-radius:100px;font-size:0.7rem;font-weight:600;background:rgba(255,255,255,.15)}}
.container{{max-width:1400px;margin:0 auto;padding:24px}}
.kpi-grid{{display:grid;grid-template-columns:repeat(6,1fr);gap:14px;margin-bottom:20px}}
.kpi{{background:var(--card);border-radius:14px;padding:18px;border:1px solid var(--border);box-shadow:0 1px 3px rgba(0,0,0,.06);transition:.2s}}
.kpi:hover{{box-shadow:0 4px 12px rgba(0,0,0,.1);transform:translateY(-2px)}}
.kpi .icon{{font-size:1.4rem;margin-bottom:8px}}
.kpi .val{{font-size:1.4rem;font-weight:700;color:var(--dark);margin-bottom:2px}}
.kpi .lbl{{font-size:0.72rem;color:var(--muted);font-weight:500;text-transform:uppercase;letter-spacing:.04em}}
.kpi .trend{{font-size:0.75rem;font-weight:600;margin-top:6px}}
.kpi .trend.up{{color:var(--green)}} .kpi .trend.down{{color:var(--red)}}
.grid-2{{display:grid;grid-template-columns:2fr 1fr;gap:16px;margin-bottom:16px}}
.grid-3{{display:grid;grid-template-columns:repeat(3,1fr);gap:16px;margin-bottom:16px}}
.grid-2b{{display:grid;grid-template-columns:1fr 1fr;gap:16px;margin-bottom:16px}}
.card{{background:var(--card);border-radius:14px;padding:20px;border:1px solid var(--border);box-shadow:0 1px 3px rgba(0,0,0,.06)}}
.card-title{{font-size:0.78rem;font-weight:600;color:var(--muted);text-transform:uppercase;letter-spacing:.05em;margin-bottom:16px;display:flex;align-items:center;gap:6px}}
canvas{{max-height:230px}}
table{{width:100%;border-collapse:collapse;font-size:0.8rem}}
th{{text-align:left;padding:8px 12px;color:var(--muted);font-weight:600;border-bottom:2px solid var(--border);font-size:0.72rem;text-transform:uppercase}}
td{{padding:9px 12px;border-bottom:1px solid var(--border)}}
tr:last-child td{{border:none}}
tr:hover td{{background:#f9fafb}}
.pill{{display:inline-block;padding:2px 10px;border-radius:100px;font-size:0.7rem;font-weight:600}}
.pill.green{{background:var(--green-bg);color:var(--green)}}
.pill.red{{background:var(--red-bg);color:var(--red)}}
.pill.blue{{background:var(--blue-bg);color:var(--blue)}}
.pill.purple{{background:var(--purple-bg);color:var(--purple)}}
.bar-row{{display:flex;align-items:center;gap:10px;margin-bottom:10px}}
.bar-row .name{{font-size:0.78rem;width:130px;flex-shrink:0;color:var(--text);font-weight:500}}
.bar-wrap{{flex:1;height:8px;background:#f3f4f6;border-radius:100px;overflow:hidden}}
.bar-fill{{height:100%;border-radius:100px;transition:width 1s cubic-bezier(.16,1,.3,1)}}
.bar-row .val{{font-size:0.75rem;font-weight:700;width:70px;text-align:right;color:var(--dark)}}
.forecast-item{{display:flex;align-items:center;justify-content:space-between;padding:12px 0;border-bottom:1px solid var(--border)}}
.forecast-item:last-child{{border:none}}
.forecast-item .month{{font-weight:600;font-size:0.85rem}}
.forecast-item .amount{{font-weight:700;color:var(--blue)}}
.forecast-item .arrow{{color:var(--green);font-size:0.75rem;font-weight:600}}
@media(max-width:900px){{
  .kpi-grid{{grid-template-columns:repeat(3,1fr)}}
  .grid-2,.grid-3,.grid-2b{{grid-template-columns:1fr}}
}}
</style>
</head>
<body>

<div class="topbar">
  <h1>📊 Sales Analytics Dashboard</h1>
  <div style="display:flex;align-items:center;gap:10px;flex-wrap:wrap">
    <span class="badge">12-Month Analysis</span>
    <span class="badge">Live Forecast</span>
    <span class="meta">Updated: {dt}</span>
  </div>
</div>

<div class="container">

  <!-- KPIs -->
  <div class="kpi-grid" id="kpiGrid"></div>

  <!-- Revenue Trend + Category Donut -->
  <div class="grid-2">
    <div class="card">
      <div class="card-title">📈 Monthly Revenue & Profit Trend</div>
      <canvas id="revenueChart"></canvas>
    </div>
    <div class="card">
      <div class="card-title">📦 Revenue by Category</div>
      <canvas id="categoryChart"></canvas>
    </div>
  </div>

  <!-- Region bars + Channel + Segment -->
  <div class="grid-3">
    <div class="card">
      <div class="card-title">🌍 Revenue by Region</div>
      <div id="regionBars"></div>
    </div>
    <div class="card">
      <div class="card-title">🛒 Sales by Channel</div>
      <canvas id="channelChart"></canvas>
    </div>
    <div class="card">
      <div class="card-title">👥 Revenue by Segment</div>
      <canvas id="segmentChart"></canvas>
    </div>
  </div>

  <!-- Top Products + Weekday + Forecast -->
  <div class="grid-2b">
    <div class="card">
      <div class="card-title">🏆 Top Products by Revenue</div>
      <table>
        <thead><tr><th>#</th><th>Product</th><th>Revenue</th><th>Profit</th><th>Units</th></tr></thead>
        <tbody id="productTable"></tbody>
      </table>
    </div>
    <div class="card">
      <div class="card-title">📅 Revenue by Weekday</div>
      <canvas id="weekdayChart"></canvas>
    </div>
  </div>

  <!-- MoM Growth + Forecast -->
  <div class="grid-2b">
    <div class="card">
      <div class="card-title">📊 Month-over-Month Growth %</div>
      <canvas id="growthChart"></canvas>
    </div>
    <div class="card">
      <div class="card-title">🔮 Revenue Forecast — Next 3 Months</div>
      <div id="forecastList"></div>
    </div>
  </div>

</div>

<script>
const D = {dj};
const s = D.summary;
const COLORS = ['#2563eb','#7c3aed','#059669','#d97706','#0891b2','#dc2626'];
const fmt = v => '€' + Math.round(v).toLocaleString();
const fmtK = v => v >= 1000000 ? '€'+(v/1000000).toFixed(1)+'M' : v >= 1000 ? '€'+(v/1000).toFixed(0)+'K' : '€'+Math.round(v);

// KPIs
const kpis = [
  {{icon:'💰', val: fmtK(s.total_revenue),   lbl:'Total Revenue',    trend:`+${{s.mom_growth}}% MoM`, up: s.mom_growth>=0}},
  {{icon:'📈', val: fmtK(s.total_profit),    lbl:'Total Profit',     trend:`${{s.avg_margin}}% margin`, up:true}},
  {{icon:'🛒', val: s.total_orders.toLocaleString(), lbl:'Total Orders', trend:'12 months', up:true}},
  {{icon:'📦', val: s.total_units.toLocaleString(),  lbl:'Units Sold',   trend:'all products', up:true}},
  {{icon:'🎯', val: '€'+s.avg_order_value,   lbl:'Avg Order Value',  trend:'per transaction', up:true}},
  {{icon:'💹', val: s.avg_margin+'%',         lbl:'Avg Margin',       trend:'gross profit', up: s.avg_margin > 40}},
];
document.getElementById('kpiGrid').innerHTML = kpis.map(k => `
  <div class="kpi">
    <div class="icon">${{k.icon}}</div>
    <div class="val">${{k.val}}</div>
    <div class="lbl">${{k.lbl}}</div>
    <div class="trend ${{k.up?'up':'down'}}">${{k.up?'↑':'↓'}} ${{k.trend}}</div>
  </div>`).join('');

// Revenue + Profit trend
const months  = Object.keys(D.monthly);
const revs    = months.map(m => D.monthly[m].revenue);
const profits = months.map(m => D.monthly[m].profit);
const forecMonths = Object.keys(D.forecasts);
const forecVals   = Object.values(D.forecasts);
new Chart(document.getElementById('revenueChart'), {{
  type:'line',
  data:{{
    labels:[...months,...forecMonths],
    datasets:[
      {{label:'Revenue', data:[...revs,...forecMonths.map(()=>null)], borderColor:'#2563eb', backgroundColor:'rgba(37,99,235,.08)', fill:true, tension:.4, pointRadius:3, borderWidth:2}},
      {{label:'Profit',  data:[...profits,...forecMonths.map(()=>null)], borderColor:'#059669', backgroundColor:'rgba(5,150,105,.06)', fill:true, tension:.4, pointRadius:3, borderWidth:2}},
      {{label:'Forecast',data:[...revs.map(()=>null), revs[revs.length-1], ...forecVals], borderColor:'#7c3aed', borderDash:[6,3], tension:.4, pointRadius:3, borderWidth:2, fill:false}},
    ]
  }},
  options:{{responsive:true,plugins:{{legend:{{labels:{{font:{{size:11}}}}}}}},scales:{{
    x:{{ticks:{{maxTicksLimit:8,font:{{size:10}}}},grid:{{color:'rgba(0,0,0,.04)'}}}},
    y:{{ticks:{{callback:v=>fmtK(v),font:{{size:10}}}},grid:{{color:'rgba(0,0,0,.04)'}}}}
  }}}}
}});

// Category donut
const cats    = Object.keys(D.by_category);
const catRevs = cats.map(c => D.by_category[c].revenue);
new Chart(document.getElementById('categoryChart'), {{
  type:'doughnut',
  data:{{labels:cats, datasets:[{{data:catRevs, backgroundColor:COLORS, borderWidth:0}}]}},
  options:{{responsive:true, plugins:{{legend:{{position:'bottom',labels:{{font:{{size:11}}}}}}}}}}
}});

// Region bars
const regions  = Object.entries(D.by_region).sort((a,b)=>b[1].revenue-a[1].revenue);
const maxRev   = regions[0][1].revenue;
document.getElementById('regionBars').innerHTML = regions.map((r,i) => `
  <div class="bar-row">
    <div class="name">${{r[0]}}</div>
    <div class="bar-wrap"><div class="bar-fill" style="width:${{r[1].revenue/maxRev*100}}%;background:${{COLORS[i%COLORS.length]}}"></div></div>
    <div class="val">${{fmtK(r[1].revenue)}}</div>
  </div>`).join('');

// Channel bar chart
const chans   = Object.keys(D.by_channel);
const chanRevs= chans.map(c => D.by_channel[c].revenue);
new Chart(document.getElementById('channelChart'), {{
  type:'bar',
  data:{{labels:chans, datasets:[{{data:chanRevs, backgroundColor:COLORS, borderRadius:6, borderSkipped:false}}]}},
  options:{{responsive:true, plugins:{{legend:{{display:false}}}}, scales:{{
    x:{{ticks:{{font:{{size:10}}}},grid:{{display:false}}}},
    y:{{ticks:{{callback:v=>fmtK(v),font:{{size:10}}}},grid:{{color:'rgba(0,0,0,.04)'}}}}
  }}}}
}});

// Segment polar
const segs    = Object.keys(D.by_segment);
const segRevs = segs.map(s => D.by_segment[s].revenue);
new Chart(document.getElementById('segmentChart'), {{
  type:'polarArea',
  data:{{labels:segs, datasets:[{{data:segRevs, backgroundColor:COLORS.map(c=>c+'99'), borderWidth:0}}]}},
  options:{{responsive:true, plugins:{{legend:{{position:'bottom',labels:{{font:{{size:11}}}}}}}}}}
}});

// Top products table
const prods = Object.entries(D.by_product).slice(0,8);
document.getElementById('productTable').innerHTML = prods.map((p,i)=>`
  <tr>
    <td><strong>#${{i+1}}</strong></td>
    <td>${{p[0]}}</td>
    <td><strong>€${{Math.round(p[1].revenue).toLocaleString()}}</strong></td>
    <td style="color:#059669">€${{Math.round(p[1].profit).toLocaleString()}}</td>
    <td style="color:#6b7280">${{p[1].units.toLocaleString()}}</td>
  </tr>`).join('');

// Weekday chart
const wdays = Object.keys(D.by_weekday);
const wrevs = Object.values(D.by_weekday);
new Chart(document.getElementById('weekdayChart'), {{
  type:'bar',
  data:{{labels:wdays.map(d=>d.slice(0,3)), datasets:[{{data:wrevs, backgroundColor:'#2563eb22', borderColor:'#2563eb', borderWidth:2, borderRadius:6}}]}},
  options:{{responsive:true, plugins:{{legend:{{display:false}}}}, scales:{{
    x:{{ticks:{{font:{{size:10}}}},grid:{{display:false}}}},
    y:{{ticks:{{callback:v=>fmtK(v),font:{{size:10}}}},grid:{{color:'rgba(0,0,0,.04)'}}}}
  }}}}
}});

// MoM Growth
const growthMonths = Object.keys(D.mom_growth);
const growthVals   = Object.values(D.mom_growth);
new Chart(document.getElementById('growthChart'), {{
  type:'bar',
  data:{{labels:growthMonths, datasets:[{{
    data:growthVals,
    backgroundColor: growthVals.map(v => v>=0 ? 'rgba(5,150,105,.2)' : 'rgba(220,38,38,.2)'),
    borderColor:     growthVals.map(v => v>=0 ? '#059669' : '#dc2626'),
    borderWidth:2, borderRadius:4
  }}]}},
  options:{{responsive:true,plugins:{{legend:{{display:false}}}},scales:{{
    x:{{ticks:{{maxTicksLimit:8,font:{{size:10}}}},grid:{{display:false}}}},
    y:{{ticks:{{callback:v=>v+'%',font:{{size:10}}}},grid:{{color:'rgba(0,0,0,.04)'}}}}
  }}}}
}});

// Forecast list
const lastRev = revs[revs.length-1];
document.getElementById('forecastList').innerHTML = Object.entries(D.forecasts).map(([m,v],i) => {{
  const chg = ((v - lastRev) / lastRev * 100).toFixed(1);
  const colors = ['#2563eb','#7c3aed','#059669'];
  return `<div class="forecast-item">
    <div>
      <div class="month">${{m}}</div>
      <div style="font-size:.72rem;color:#6b7280;margin-top:2px">Projected</div>
    </div>
    <div style="text-align:right">
      <div class="amount" style="color:${{colors[i]}}">${{fmt(v)}}</div>
      <div class="arrow">↑ +${{chg}}% vs last month</div>
    </div>
  </div>`;
}}).join('');
</script>
</body>
</html>"""

    Path("reports").mkdir(exist_ok=True)
    DASHBOARD_FILE.write_text(html, encoding="utf-8")
    print(f"✅ Dashboard → {DASHBOARD_FILE}")


def main():
    if not DATA_FILE.exists():
        print("❌ Run analyzer.py first!")
        return
    data = json.loads(DATA_FILE.read_text())
    build(data)


if __name__ == "__main__":
    main()
