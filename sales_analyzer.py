
import pandas as pd

df = pd.read_csv("sales_data.csv")

df["total_sales"] = df["quantity"] * df["price"]

print("Total Revenue:", df["total_sales"].sum())

print("\nRevenue by Category:")
print(df.groupby("category")["total_sales"].sum())

print("\nTop Selling Product (by revenue):")
print(df.loc[df["total_sales"].idxmax()])

print("\nAverage Order Value:")
print(df["total_sales"].mean())
