import os
import matplotlib.pyplot as plt

def generate_plots(df):
    os.makedirs("reports/figures", exist_ok=True)

    # 1. Sales over time
    plt.figure(figsize=(8, 5))
    yearly = df.groupby("Year")["Sales_Volume"].sum().sort_index()
    yearly.plot(marker="o")
    plt.title("BMW Sales Volume Over Time")
    plt.tight_layout()
    plt.savefig("reports/figures/sales_trend.png")
    plt.close()

    # 2. Revenue by model
    plt.figure(figsize=(10, 6))
    df["Revenue"] = df["Price_USD"] * df["Sales_Volume"]
    top_models = (
        df.groupby("Model")["Revenue"]
        .sum()
        .sort_values(ascending=False)
        .head(10)
    )
    top_models.plot(kind="bar")
    plt.xticks(rotation=45, ha="right")
    plt.title("Top 10 Models by Revenue")
    plt.tight_layout()
    plt.savefig("reports/figures/revenue_by_model.png")
    plt.close()

    # 3. Sales by region
    plt.figure(figsize=(8, 5))
    region_sales = df.groupby("Region")["Sales_Volume"].sum()
    region_sales.plot(kind="bar")
    plt.xticks(rotation=30, ha="right")
    plt.title("Sales Volume by Region")
    plt.tight_layout()
    plt.savefig("reports/figures/sales_by_region.png")
    plt.close()
