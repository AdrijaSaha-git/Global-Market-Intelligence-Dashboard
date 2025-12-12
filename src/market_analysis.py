
import pandas as pd
import matplotlib.pyplot as plt
from pathlib import Path


# ------------------ Data Loading ------------------ #

def load_revenue_data(excel_path: str) -> pd.DataFrame:
    """
    Loading the company revenue data from the Excel file global_revenue_sample

    Columns to be expected:
    - company
    - sector
    - region
    - year
    - revenue_usd_billion
    """
    df = pd.read_excel(excel_path)

    # Basic cleaning: ensure correct dtypes
    df["year"] = df["year"].astype(int)
    df["revenue_usd_billion"] = df["revenue_usd_billion"].astype(float)

    return df


# ------------------ CAGR Calculation ------------------ #

def calculate_cagr_by_company(df: pd.DataFrame) -> pd.DataFrame:
    """
    Calculating CAGR (Compound Annual Growth Rate) for each company.

    CAGR formula:
        CAGR = (Ending value / Beginning value)^(1 / number_of_years) - 1
    """

    def _cagr(group: pd.DataFrame) -> float:
        group_sorted = group.sort_values("year")
        start_rev = group_sorted["revenue_usd_billion"].iloc[0]
        end_rev = group_sorted["revenue_usd_billion"].iloc[-1]
        n_years = group_sorted["year"].iloc[-1] - group_sorted["year"].iloc[0]

        if n_years == 0 or start_rev == 0:
            return 0.0

        return (end_rev / start_rev) ** (1 / n_years) - 1

    cagr_series = df.groupby("company").apply(_cagr)

    cagr_df = cagr_series.reset_index(name="cagr")
    return cagr_df


# ------------------ Market Share ------------------ #

def calculate_market_share_latest_year(df: pd.DataFrame) -> pd.DataFrame:
    """
    Calculating the market share of each company within its sector
    for the most recent year in the dataset.
    """
    latest_year = df["year"].max()
    latest_df = df[df["year"] == latest_year].copy()

    # Total revenue per sector
    sector_totals = latest_df.groupby("sector")["revenue_usd_billion"].transform("sum")

    latest_df["market_share_pct"] = (
        latest_df["revenue_usd_billion"] / sector_totals * 100
    )

    return latest_df[["company", "sector", "region", "year",
                      "revenue_usd_billion", "market_share_pct"]]


# ------------------ Visualization Helpers ------------------ #

def plot_revenue_timeseries(df: pd.DataFrame, output_dir: Path) -> Path:
    """
    Plotting revenue over time for each company on the same chart.
    """
    pivot = df.pivot_table(
        index="year",
        columns="company",
        values="revenue_usd_billion",
        aggfunc="sum"
    )

    fig, ax = plt.subplots()
    pivot.plot(ax=ax, marker="o")
    ax.set_title("Company Revenue Over Time")
    ax.set_xlabel("Year")
    ax.set_ylabel("Revenue (USD billions)")
    ax.grid(True)
    fig.tight_layout()

    output_path = output_dir / "revenue_timeseries.png"
    fig.savefig(output_path)
    plt.close(fig)

    return output_path


def plot_top_companies_by_cagr(cagr_df: pd.DataFrame, output_dir: Path,
                               top_n: int = 5) -> Path:
    """
    Bar chart of top N companies by CAGR.
    """
    top_cagr = cagr_df.sort_values("cagr", ascending=False).head(top_n)

    fig, ax = plt.subplots()
    ax.bar(top_cagr["company"], top_cagr["cagr"] * 100)  # convert to %
    ax.set_title(f"Top {top_n} Companies by CAGR")
    ax.set_ylabel("CAGR (%)")
    ax.set_xticklabels(top_cagr["company"], rotation=45, ha="right")
    fig.tight_layout()

    output_path = output_dir / "top_companies_cagr.png"
    fig.savefig(output_path)
    plt.close(fig)

    return output_path


def plot_market_share(latest_df: pd.DataFrame, output_dir: Path) -> Path:
    """
    Plotting market share by company within each sector (stacked bar).
    """
    # Pivot: index = sector, columns = company, values = market_share_pct
    pivot = latest_df.pivot_table(
        index="sector",
        columns="company",
        values="market_share_pct",
        aggfunc="sum"
    )

    fig, ax = plt.subplots()
    pivot.plot(kind="bar", stacked=True, ax=ax)
    ax.set_title("Market Share by Sector (Latest Year)")
    ax.set_ylabel("Market Share (%)")
    ax.legend(title="Company", bbox_to_anchor=(1.05, 1), loc="upper left")
    fig.tight_layout()

    output_path = output_dir / "market_share_latest_year.png"
    fig.savefig(output_path)
    plt.close(fig)

    return output_path
