import pandas as pd

# Load transaction data
df = pd.read_csv("Data/Raw/transactions.csv")

# 1. Detect duplicate invoice numbers
df["duplicate_invoice"] = df.duplicated(
    subset=["vendor", "invoice_number"],
    keep=False
)

# 2. Detect duplicate payment references
df["duplicate_payment_reference"] = df.duplicated(
    subset=["payment_reference"],
    keep=False
)

# 3. Detect repeated vendor and amount combinations
df["repeated_vendor_amount"] = df.duplicated(
    subset=["vendor", "amount"],
    keep=False
)

# 4. Combine duplicate payment flags
df["duplicate_payment_flag"] = (
    df["duplicate_invoice"]
    | df["duplicate_payment_reference"]
    | df["repeated_vendor_amount"]
)

# Add investigation status
df["audit_alert"] = df["duplicate_payment_flag"].apply(
    lambda x: "Potential Duplicate Payment" if x else "No Duplicate Indicator"
)

# Save report
df.to_csv("Data/duplicate_payment_report.csv", index=False)

# Display results
print("\nDUPLICATE PAYMENT DETECTION REPORT")
print(df[[
    "transaction_id",
    "vendor",
    "amount",
    "invoice_number",
    "duplicate_invoice",
    "duplicate_payment_reference",
    "repeated_vendor_amount",
    "audit_alert"
]])

print("\nPotential duplicate transactions:",
      df["duplicate_payment_flag"].sum())

print("\nDuplicate payment detection completed!")