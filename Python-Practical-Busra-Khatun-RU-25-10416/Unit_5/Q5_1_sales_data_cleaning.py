# Name: Busra Khatun
# ERP Number: RU-25-10416
# Unit: 5
# Question Number: 5.1
# End-to-End Sales Data Cleaning & Aggregation

from pathlib import Path
import pandas as pd
import numpy as np

folder = Path(__file__).parent
csv_path = folder / "sales_data.csv"

data = [
    [1001, "2026-11-01", "North", "Electronics", "Mouse", 3, 500],
    [1002, "2026-11-02", "South", "Stationery", "Notebook", 10, 60],
    [1003, "2026-11-03", "East", "Electronics", "Keyboard", 2, 1200],
    [1004, "2026-11-04", "West", "Furniture", "Chair", 1, 3500],
    [1005, "2026-11-05", "North", "Stationery", "Pen", 20, 15],
    [1006, "2026-11-06", "South", "Electronics", "Headphones", 2, 1500],
    [1007, "2026-11-07", "East", "Furniture", "Desk", 1, 6000],
    [1008, "2026-11-08", "West", "Stationery", "File", 5, 80],
    [1009, "2026-11-09", "North", "Electronics", "Mouse", 4, 500],
    [1010, "2026-11-10", "South", "Furniture", "Chair", 2, 3500],
    [1011, "2026-11-11", "East", "Stationery", "Notebook", 8, 60],
    [1012, "2026-11-12", "West", "Electronics", "Keyboard", 1, 1200],
    [1013, "2026-11-13", "North", "Furniture", "Desk", 1, 6000],
    [1014, "2026-11-14", "South", "Stationery", "Pen", 15, 15],
    [1015, "2026-11-15", "East", "Electronics", "Headphones", 3, 1500],
]
columns = ["Order_ID", "Date", "Region", "Category", "Product", "Units_Sold", "Unit_Price"]
df = pd.DataFrame(data, columns=columns)

# Add intentional missing values and two duplicate rows.
df.loc[2, "Units_Sold"] = np.nan
df.loc[6, "Region"] = np.nan
df = pd.concat([df, df.iloc[[0, 3]]], ignore_index=True)
df.to_csv(csv_path, index=False)

print("========== ORIGINAL DATA ==========")
print(df.to_string(index=False))
print("\nMissing values before cleaning:")
print(df.isnull().sum())

df = df.drop_duplicates().copy()
df["Units_Sold"] = df["Units_Sold"].fillna(df["Units_Sold"].median())
df["Region"] = df["Region"].fillna(df["Region"].mode()[0])
df["Units_Sold"] = df["Units_Sold"].astype(int)

# Series arithmetic creates Total_Sales.
units = df["Units_Sold"]
price = df["Unit_Price"]
df["Total_Sales"] = units * price

print("\n========== CLEANED DATA ==========")
print(df.to_string(index=False))
print("\nRows with Total_Sales above Rs. 2000 (using loc):")
print(df.loc[df["Total_Sales"] > 2000, ["Order_ID", "Product", "Total_Sales"]].to_string(index=False))
print("\nFirst five rows using iloc:")
print(df.iloc[:5].to_string(index=False))

print("\n========== REGION SUMMARY ==========")
print(df.groupby("Region")["Total_Sales"].agg(["sum", "mean", "count"]).round(2))
print("\n========== CATEGORY SUMMARY ==========")
print(df.groupby("Category")["Total_Sales"].agg(["sum", "mean", "count"]).round(2))
print("\n========== DESCRIPTIVE STATISTICS ==========")
print(df.describe().round(2))

cleaned_path = folder / "sales_cleaned.csv"
df.to_csv(cleaned_path, index=False)
print(f"\nSaved input dataset: {csv_path.name}")
print(f"Saved cleaned dataset: {cleaned_path.name}")
