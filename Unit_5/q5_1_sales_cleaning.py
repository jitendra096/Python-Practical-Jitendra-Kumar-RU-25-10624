# Name: Himanshu Kumar
# Roll Number: RU-25-10585
# Unit: 5
# Question Number: 5.1 - End-to-End Sales Data Cleaning & Aggregation

import numpy as np
import pandas as pd


def main():
    data = [
        ("ORD01", "2026-10-01", "North", "Electronics", "Laptop", 2, 55000),
        ("ORD02", "2026-10-02", "South", "Electronics", "Mouse", 10, 500),
        ("ORD03", "2026-10-03", "East", "Furniture", "Chair", 4, 3500),
        ("ORD04", "2026-10-04", "West", "Stationery", "Notebook", np.nan, 120),
        ("ORD05", "2026-10-05", "North", "Furniture", "Desk", 2, np.nan),
        ("ORD06", "2026-10-06", "South", "Stationery", "Pen Set", 15, 150),
        ("ORD07", "2026-10-07", "East", "Electronics", "Keyboard", 5, 1800),
        ("ORD08", "2026-10-08", np.nan, "Electronics", "Monitor", 3, 12000),
        ("ORD09", "2026-10-09", "West", "Furniture", "Lamp", 6, 950),
        ("ORD10", "2026-10-10", "North", "Stationery", "Marker", 20, 40),
        ("ORD11", "2026-10-11", "South", "Electronics", "Headset", np.nan, 2500),
        ("ORD12", "2026-10-12", "East", "Furniture", "Bookshelf", 2, 6500),
        ("ORD13", "2026-10-13", "West", "Electronics", "Webcam", 4, 3000),
        ("ORD14", "2026-10-14", "North", "Furniture", "Chair", 3, 3500),
        ("ORD15", "2026-10-15", "South", "Stationery", "Folder", 12, 80),
        # Intentional 2 duplicate rows
        ("ORD01", "2026-10-01", "North", "Electronics", "Laptop", 2, 55000),
        ("ORD07", "2026-10-07", "East", "Electronics", "Keyboard", 5, 1800),
    ]

    cols = ["Order_ID", "Date", "Region", "Category", "Product", "Units_Sold", "Unit_Price"]
    df = pd.DataFrame(data, columns=cols)

    print("Initial Shape (with duplicates):", df.shape)
    print("Missing values before cleaning:\n", df.isna().sum())

    # Remove duplicates
    df = df.drop_duplicates().reset_index(drop=True)

    # Impute missing values using median/mode
    df["Units_Sold"] = df["Units_Sold"].fillna(df["Units_Sold"].median())
    df["Unit_Price"] = df["Unit_Price"].fillna(df["Unit_Price"].median())
    df["Region"] = df["Region"].fillna(df["Region"].mode()[0])

    # Series arithmetic for Total_Sales
    df["Total_Sales"] = df["Units_Sold"] * df["Unit_Price"]

    print("\nCleaned Shape:", df.shape)
    print("Missing values after cleaning:\n", df.isna().sum())

    # Filter using loc and iloc
    high_value = df.loc[df["Total_Sales"] > 10000, ["Order_ID", "Region", "Product", "Total_Sales"]]
    print("\nHigh-Value Orders (loc > Rs.10,000):")
    print(high_value.to_string(index=False))

    print("\nFirst 3 Rows (iloc):")
    print(df.iloc[:3, :5].to_string(index=False))

    # Grouped summaries
    region_summary = df.groupby("Region")["Total_Sales"].agg(["sum", "mean", "count"])
    category_summary = df.groupby("Category")["Total_Sales"].agg(["sum", "mean", "count"])

    print("\n--- SALES BY REGION ---")
    print(region_summary)

    print("\n--- SALES BY CATEGORY ---")
    print(category_summary)

    print("\n--- DESCRIPTIVE STATISTICS ---")
    print(df[["Units_Sold", "Unit_Price", "Total_Sales"]].describe().round(2))

    # Save cleaned CSV summary
    region_summary.to_csv("sales_summary.csv")
    print("\nSaved region summary to 'sales_summary.csv'.")


if __name__ == "__main__":
    main()
