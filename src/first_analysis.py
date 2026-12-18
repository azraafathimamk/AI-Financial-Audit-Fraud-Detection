import pandas as pd

df = pd.read_csv("Data/Raw/transactions.csv")

# 1. Total transaction amount
print("TOTAL TRANSACTION AMOUNT:", df["amount"].sum())

# 2. Possible duplicate transactions
duplicates = df[df.duplicated(
    subset=["vendor", "category", "amount"],
    keep=False
)]

print("\nPOSSIBLE DUPLICATES:")
print(duplicates)

# 3. High-value transactions
high_value = df[df["amount"] > 30000]

print("\nHIGH-VALUE TRANSACTIONS:")
print(high_value)

# 4. Vendor-wise summary
print("\nVENDOR SUMMARY:")
print(df.groupby("vendor")["amount"].sum())

