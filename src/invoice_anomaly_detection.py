import pandas as pd

# Load transaction data
df = pd.read_csv("Data/Raw/transactions.csv")

# 1. Detect unusually high invoice amounts
high_limit = 30000
df["high_amount_flag"] = df["amount"] > high_limit

# 2. Detect duplicate invoice numbers
df["duplicate_invoice_flag"] = df.duplicated(
    subset=["vendor", "invoice_number"],
    keep=False
)

# 3. Detect missing invoice numbers
df["missing_invoice_flag"] = (
    df["invoice_number"].isna()
    | (df["invoice_number"].astype(str).str.strip() == "")
)

# 4. Detect invalid invoice dates
df["transaction_date"] = pd.to_datetime(
    df["transaction_date"],
    errors="coerce"
)

df["invalid_date_flag"] = df["transaction_date"].isna()

# Combine anomaly indicators
flag_columns = [
    "high_amount_flag",
    "duplicate_invoice_flag",
    "missing_invoice_flag",
    "invalid_date_flag"
]

df["anomaly_flag"] = df[flag_columns].any(axis=1)

# Create audit alert
df["anomaly_status"] = df["anomaly_flag"].apply(
    lambda x: "Potential Invoice Anomaly" if x else "No Anomaly Detected"
)

# Save report
df.to_csv("Data/invoice_anomaly_report.csv", index=False)

# Display results
print("\nINVOICE ANOMALY REPORT")

print(df[[
    "transaction_id",
    "vendor",
    "amount",
    "invoice_number",
    "high_amount_flag",
    "duplicate_invoice_flag",
    "missing_invoice_flag",
    "invalid_date_flag",
    "anomaly_status"
]])

print("\nPotential invoice anomalies:", df["anomaly_flag"].sum())

print("\nInvoice anomaly detection completed!")