
import pandas as pd

# Step 1: Create product sales data
data = {
    "Product": ["Milk", "Bread", "Rice", "Sugar", "Oil",
                "Eggs", "Tea", "Flour"],
    "Price": [120, 80, 250, 150, 300, 200, 450, 100],
    "Quantity": [10, 20, 5, 8, 4, 12, 3, 15]
}

# Step 2: Create DataFrame
df = pd.DataFrame(data)

# Step 3: Calculate revenue
df["Revenue"] = df["Price"] * df["Quantity"]

# Step 4: Display complete data
print("\nCOMPLETE PRODUCT DATA")
print(df)

# Step 5: Select specific columns
print("\nPRODUCT AND PRICE")
print(df[["Product", "Price"]])

# Step 6: Select rows using loc
print("\nFIRST THREE PRODUCTS USING LOC")
print(df.loc[0:2])

# Step 7: Select rows using iloc
print("\nFIRST THREE PRODUCTS USING ILOC")
print(df.iloc[0:3])

# Step 8: Filter expensive products
print("\nPRODUCTS WITH PRICE ABOVE 200")
print(df[df["Price"] > 200])

# Step 9: Filter products with multiple conditions
print("\nPRICE ABOVE 100 AND QUANTITY ABOVE 5")
print(df[
    (df["Price"] > 100) &
    (df["Quantity"] > 5)
])

# Step 10: Filter using isin()
print("\nSELECTED PRODUCTS")
print(df[df["Product"].isin(["Milk", "Rice", "Tea"])])

# Step 11: Filter using between()
print("\nPRODUCTS WITH PRICE BETWEEN 100 AND 250")
print(df[df["Price"].between(100, 250)])

# Step 12: Find high-revenue products
print("\nPRODUCTS WITH REVENUE ABOVE 1500")
print(df[df["Revenue"] > 1500])

print("\nFILTERING COMPLETED")
