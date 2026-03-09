import pandas as pd

# Load dataset
data = pd.read_csv("sales_data.csv")

# Display first rows
print("Dataset Preview")
print(data.head())

# Inspect dataset information
print("\nDataset Info")
print(data.info())

# Check missing values
print("\nMissing Values")
print(data.isnull().sum())

# Remove missing values
data = data.dropna()

# Filtering example
electronics = data[data["category"] == "Electronics"]

print("\nElectronics Products")
print(electronics)

# Grouping and aggregation
sales_summary = data.groupby("category").agg({
    "price": "mean",
    "quantity": "sum"
})

print("\nSales Summary by Category")
print(sales_summary)