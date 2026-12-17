#End-to-End Sales Data Cleaning & Aggregation

import pandas as pd
import numpy as np

# STEP 1: Create a DataFrame with 15+ sales transactions

data = {
    "Order_ID": [
        101, 102, 103, 104, 105,
        106, 107, 108, 109, 110,
        111, 112, 113, 114, 115,
        103, 108
    ],

    "Date": [
        "2026-12-01", "2026-12-02", "2026-12-03",
        "2026-12-04", "2026-12-05", "2026-12-06",
        "2026-12-07", "2026-12-08", "2026-12-09",
        "2026-12-10", "2026-12-11", "2026-12-12",
        "2026-12-13", "2026-12-14", "2026-12-15",
        "2026-12-03", "2026-12-08"
    ],

    "Region": [
        "North", "South", "East", "West", np.nan,
        "North", "South", "East", "West", "North",
        "South", "East", "West", "North", "South",
        "East", "East"
    ],

    "Category": [
        "Electronics", "Clothing", "Food", "Electronics",
        "Food", "Clothing", np.nan, "Electronics",
        "Food", "Clothing", "Electronics", "Food",
        "Clothing", "Electronics", "Food",
        "Food", "Electronics"
    ],

    "Product": [
        "Laptop", "Shirt", "Rice", "Mobile", "Wheat",
        "Jeans", "Milk", "Tablet", "Oil", "Jacket",
        "Headphones", "Sugar", "Shoes", "Camera",
        "Pulses", "Rice", "Tablet"
    ],

    "Units_Sold": [
        2, 5, 10, np.nan, 8,
        4, 12, 3, 6, 5,
        2, 9, np.nan, 3, 7,
        10, 3
    ],

    "Unit_Price": [
        50000, 800, 60, 20000, np.nan,
        1500, 50, 12000, 140, 2500,
        3000, 55, 1800, 25000, 100,
        60, 12000
    ]
}

df = pd.DataFrame(data)

print("ORIGINAL SALES DATA")
print(df)

# STEP 2: Check missing values

print("\nMISSING VALUES")
print(df.isnull().sum())

# STEP 3: Remove duplicate rows

df = df.drop_duplicates()

print("\nDATA AFTER REMOVING DUPLICATES")
print(df)

# STEP 4: Fill missing values

# Fill numeric columns using median
df["Units_Sold"] = df["Units_Sold"].fillna(
    df["Units_Sold"].median()
)

df["Unit_Price"] = df["Unit_Price"].fillna(
    df["Unit_Price"].median()
)

# Fill categorical columns using mode
for column in ["Date", "Region", "Category", "Product"]:
    df[column] = df[column].fillna(
        df[column].mode()[0]
    )

print("\nDATA AFTER CLEANING")
print(df)

# STEP 5: Calculate Total_Sales using Series arithmetic

units = df["Units_Sold"]
price = df["Unit_Price"]

# Series multiplication uses index alignment
df["Total_Sales"] = units * price

print("\nSALES WITH TOTAL_SALES")
print(df[["Order_ID", "Units_Sold", "Unit_Price", "Total_Sales"]])

# STEP 6: Demonstrate loc indexing

print("\nUSING LOC")
print(df.loc[df["Region"] == "North"])

# STEP 7: Demonstrate iloc indexing

print("\nUSING ILOC")
print(df.iloc[0:5, 0:4])

# STEP 8: Filter sales above 10000

print("\nSALES ABOVE 10000")
filtered_data = df.loc[df["Total_Sales"] > 10000]
print(filtered_data)

# STEP 9: Group by Region

print("\nREGION-WISE SALES SUMMARY")

region_summary = df.groupby("Region").agg(
    Total_Units=("Units_Sold", "sum"),
    Average_Sales=("Total_Sales", "mean"),
    Order_Count=("Order_ID", "count")
)

print(region_summary)

# STEP 10: Group by Category

print("\nCATEGORY-WISE SALES SUMMARY")

category_summary = df.groupby("Category").agg(
    Total_Units=("Units_Sold", "sum"),
    Average_Sales=("Total_Sales", "mean"),
    Order_Count=("Order_ID", "count")
)

print(category_summary)

# STEP 11: Statistical description

print("\nSTATISTICAL DESCRIPTION")
print(df.describe())

# STEP 12: Final cleaned data

print("\nFINAL CLEANED DATA")
print(df)

# Save cleaned data into CSV
df.to_csv("cleaned_sales.csv", index=False)

print("\nCleaned sales data saved successfully!")
