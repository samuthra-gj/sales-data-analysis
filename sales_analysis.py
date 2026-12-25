"""
Sales Data Analysis Using Python
Run: python sales_analysis.py
Outputs: cleaned_sales_data.csv and charts/reports in outputs/
"""
from pathlib import Path
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

ROOT = Path(__file__).resolve().parent
DATA_FILE = ROOT / "data" / "sales_data.csv"
OUTPUT_DIR = ROOT / "outputs"
OUTPUT_DIR.mkdir(exist_ok=True)

def load_and_clean_data(path: Path) -> pd.DataFrame:
    df = pd.read_csv(path)
    df.columns = df.columns.str.strip()
    df["Order_Date"] = pd.to_datetime(df["Order_Date"], errors="coerce")
    for col in ["Quantity", "Unit_Price", "Discount", "Sales"]:
        df[col] = pd.to_numeric(df[col], errors="coerce")

    # Remove rows without a valid order date or product.
    df = df.dropna(subset=["Order_Date", "Product"]).copy()
    # Fill missing city with a clear label; numeric gaps with median.
    df["City"] = df["City"].fillna("Unknown")
    for col in ["Quantity", "Unit_Price", "Discount"]:
        df[col] = df[col].fillna(df[col].median())
    df["Discount"] = df["Discount"].clip(0, 1)
    df["Quantity"] = df["Quantity"].clip(lower=0)
    # Recalculate sales so cleaned values are consistent.
    df["Sales"] = (df["Quantity"] * df["Unit_Price"] * (1 - df["Discount"])).round(2)
    df = df.drop_duplicates(subset=["Order_ID"])
    df["Month"] = df["Order_Date"].dt.to_period("M").astype(str)
    return df

def save_charts(df: pd.DataFrame) -> None:
    monthly = df.groupby("Month", as_index=False)["Sales"].sum()
    plt.figure(figsize=(10, 5))
    plt.plot(monthly["Month"], monthly["Sales"], marker="o")
    plt.title("Monthly Sales Trend")
    plt.xlabel("Month"); plt.ylabel("Sales (INR)")
    plt.xticks(rotation=45); plt.tight_layout()
    plt.savefig(OUTPUT_DIR / "monthly_sales_trend.png", dpi=160); plt.close()

    product = df.groupby("Product")["Sales"].sum().sort_values(ascending=False).head(10)
    plt.figure(figsize=(10, 5))
    product.sort_values().plot(kind="barh")
    plt.title("Top-Selling Products by Revenue")
    plt.xlabel("Sales (INR)"); plt.ylabel("Product")
    plt.tight_layout()
    plt.savefig(OUTPUT_DIR / "top_products.png", dpi=160); plt.close()

    city = df.groupby("City")["Sales"].sum().sort_values(ascending=False)
    plt.figure(figsize=(9, 5))
    city.plot(kind="bar")
    plt.title("Sales by City")
    plt.xlabel("City"); plt.ylabel("Sales (INR)")
    plt.xticks(rotation=35); plt.tight_layout()
    plt.savefig(OUTPUT_DIR / "city_sales.png", dpi=160); plt.close()

def main():
    if not DATA_FILE.exists():
        raise FileNotFoundError(f"Dataset not found: {DATA_FILE}")
    raw = pd.read_csv(DATA_FILE)
    df = load_and_clean_data(DATA_FILE)
    df.to_csv(OUTPUT_DIR / "cleaned_sales_data.csv", index=False)

    monthly = df.groupby("Month")["Sales"].sum().sort_values(ascending=False)
    products = df.groupby("Product")["Sales"].sum().sort_values(ascending=False)
    cities = df.groupby("City")["Sales"].sum().sort_values(ascending=False)

    print("\\n========== SALES DATA ANALYSIS ==========")
    print(f"Raw records: {len(raw)} | Clean records: {len(df)}")
    print(f"Total revenue: INR {df['Sales'].sum():,.2f}")
    print(f"Total units sold: {df['Quantity'].sum():,.0f}")
    print(f"Average order value: INR {df['Sales'].mean():,.2f}")
    print("\\nMonthly sales (highest first):\\n", monthly.to_string())
    print("\\nTop 5 products by revenue:\\n", products.head(5).to_string())
    print("\\nCity-wise sales:\\n", cities.to_string())

    save_charts(df)
    print(f"\\nCleaned data and charts saved in: {OUTPUT_DIR}")

if __name__ == "__main__":
    main()
