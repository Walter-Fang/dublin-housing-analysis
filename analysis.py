import pandas as pd
import matplotlib.pyplot as plt

# Load data
df = pd.read_csv("housing_data.csv")

print("Housing Data:")
print(df)
print()

# Basic statistics
average_price = df["price"].mean()
highest_price = df["price"].max()
lowest_price = df["price"].min()

print(f"Average price: €{average_price:,.0f}")
print(f"Highest price: €{highest_price:,.0f}")
print(f"Lowest price: €{lowest_price:,.0f}")
print()

# Sort by price
sorted_df = df.sort_values(by="price", ascending=False)

print("Top 3 most expensive areas:")
print(sorted_df.head(3))
print()

# Create chart
plt.figure(figsize=(10, 6))
plt.bar(df["area"], df["price"])
plt.title("Dublin Housing Prices by Area")
plt.xlabel("Area")
plt.ylabel("Price (€)")
plt.xticks(rotation=45)
plt.tight_layout()

# Save chart
plt.savefig("housing_chart.png")
plt.show()