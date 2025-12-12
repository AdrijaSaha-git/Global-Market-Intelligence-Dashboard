"""
This script is for:
1. Loading Excel data with company revenues.
2. Calculating:
   - CAGR per company
   - Market share in the latest year
3. Creating:
   - Revenue time-series chart
   - Top companies by CAGR chart
   - Market share stacked bar chart
4. Saving charts into the reports/ folder for use in presentations.
"""

from pathlib import Path

from market_analysis import (
    load_revenue_data,
    calculate_cagr_by_company,
    calculate_market_share_latest_year,
    plot_revenue_timeseries,
    plot_top_companies_by_cagr,
    plot_market_share,
)


def main():
    # ---------- Paths ----------
    project_root = Path(__file__).resolve().parents[1]
    data_path = project_root / "data" / "raw" / "global_revenue_sample.xlsx"
    reports_dir = project_root / "reports"
    reports_dir.mkdir(exist_ok=True)

    print("Loading data from:", data_path)
    df = load_revenue_data(str(data_path))
    print("Sample of data:")
    print(df.head())

    # ---------- Calculations ----------
    cagr_df = calculate_cagr_by_company(df)
    print("\nCAGR by company:")
    print(cagr_df)

    market_share_df = calculate_market_share_latest_year(df)
    print("\nMarket share (latest year):")
    print(market_share_df)

    # ---------- Charts ----------
    print("\nGenerating charts...")
    ts_path = plot_revenue_timeseries(df, reports_dir)
    cagr_chart_path = plot_top_companies_by_cagr(cagr_df, reports_dir, top_n=4)
    market_share_path = plot_market_share(market_share_df, reports_dir)

    print("\nCharts saved:")
    print(" -", ts_path)
    print(" -", cagr_chart_path)
    print(" -", market_share_path)
    print("\nYou can now insert these PNG files into PowerPoint or any presentation.")


if __name__ == "__main__":
    main()
