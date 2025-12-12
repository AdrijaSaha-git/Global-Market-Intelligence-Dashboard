# Global Market Intelligence Dashboard

This project simulates a **market intelligence dashboard** using company revenue data 
(e.g., Fortune 500, Pharma, FMCG).

## Project Goals

- Load company revenue data from Excel
- Perform basic EDA:
  - Revenue trends over time
  - CAGR (Compound Annual Growth Rate)
  - Top competitors by revenue
  - Market share within a sector
- Simple time-series analysis
- Export presentation-ready charts (PNG) for use in slides

## Tech Stack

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
