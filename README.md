# Global Market Intelligence Dashboard

A compact analytics project that analyzes multi-year company revenue data to generate actionable business insights.
It computes CAGR, studies market share, and visualizes revenue trends, producing presentation-ready charts.

## Project Goals 💻

- Load company revenue data from Excel
- Perform basic EDA:
  - Revenue trends over time
  - CAGR (Compound Annual Growth Rate)
  - Top competitors by revenue
  - Market share within a sector
- Simple time-series analysis
- Export presentation-ready charts (PNG) for use in slides

## Tech Stack 🛠️ 

- Python
- Excel
- Libraries: `pandas`, `matplotlib`, `openpyxl` (for reading Excel)

## Folder Structure

```text
Global-Market-Intelligence-Dashboard/
├── README.md
├── data/
│   └── raw/
│       └── global_revenue_sample.xlsx
├── src/
│   ├── main.py
│   └── market_analysis.py
└── reports/
    └── (exported charts as PNG)
