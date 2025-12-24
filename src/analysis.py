import pandas as pd

SUV_MODELS = {"X1", "X3", "X5", "X6"}
SEDAN_MODELS = {"3 Series", "5 Series", "7 Series"}
SPORTS_MODELS = {"M3", "M5", "i8"}

def run_analysis(df):
    df = df.copy()
    df["Revenue"] = df["Price_USD"] * df["Sales_Volume"]

    # Categorize models
    def categorize(model):
        if model in SUV_MODELS:
            return "SUV"
        if model in SEDAN_MODELS:
            return "Sedan"
        if model in SPORTS_MODELS:
            return "Sports"
        return "Other"

    df["Vehicle_Category"] = df["Model"].apply(categorize)

    revenue_by_model = df.groupby("Model")["Revenue"].sum().sort_values(ascending=False)
    sales_by_region = df.groupby("Region")["Sales_Volume"].sum().sort_values(ascending=False)
    yearly_sales = df.groupby("Year")["Sales_Volume"].sum().sort_index()

    # Key drivers
    price_sales_corr = round(df["Price_USD"].corr(df["Sales_Volume"]), 2)

    revenue_by_fuel = (
        df.groupby("Fuel_Type")["Revenue"].sum().sort_values(ascending=False)
    )

    revenue_by_category = (
        df.groupby("Vehicle_Category")["Revenue"].sum().sort_values(ascending=False)
    )

    insights = {
        "top_model": revenue_by_model.idxmax(),
        "top_model_revenue": float(revenue_by_model.max()),
        "lowest_model": revenue_by_model.idxmin(),
        "top_region": sales_by_region.idxmax(),
        "sales_trend_direction": (
            "increasing" if yearly_sales.iloc[-1] > yearly_sales.iloc[0] else "declining"
        ),
        "sales_growth_rate": round(
            (yearly_sales.iloc[-1] - yearly_sales.iloc[0]) / yearly_sales.iloc[0], 2
        ),
        "price_sales_correlation": price_sales_corr,
        "dominant_fuel_type": revenue_by_fuel.idxmax(),
        "dominant_vehicle_category": revenue_by_category.idxmax(),
    }

    return {
        "metrics": {
            "total_revenue": float(df["Revenue"].sum()),
            "average_price": float(df["Price_USD"].mean()),
            "revenue_by_model": revenue_by_model.to_dict(),
            "sales_by_region": sales_by_region.to_dict(),
            "yearly_sales_trend": yearly_sales.to_dict(),
            "revenue_by_fuel_type": revenue_by_fuel.to_dict(),
            "revenue_by_vehicle_category": revenue_by_category.to_dict(),
        },
        "insights": insights,
        "grounding_table": df[
            [
                "Model",
                "Region",
                "Fuel_Type",
                "Vehicle_Category",
                "Price_USD",
                "Sales_Volume",
                "Revenue",
            ]
        ].head(20)
    }
