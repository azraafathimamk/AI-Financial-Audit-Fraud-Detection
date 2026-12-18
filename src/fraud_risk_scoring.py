import pandas as pd

# Load detection reports
duplicate_df = pd.read_csv("Data/duplicate_payment_report.csv")
invoice_df = pd.read_csv("Data/invoice_anomaly_report.csv")
vendor_df = pd.read_csv("Data/vendor_verification_report.csv")

# Start with transaction IDs
risk = duplicate_df[["transaction_id"]].copy()

# Merge reports using transaction ID
risk = risk.merge(
    duplicate_df[["transaction_id", "duplicate_payment_flag"]],
    on="transaction_id",
    how="left"
)

risk = risk.merge(
    invoice_df[[
        "transaction_id",
        "high_amount_flag",
        "duplicate_invoice_flag",
        "invalid_date_flag"
    ]],
    on="transaction_id",
    how="left"
)

risk = risk.merge(
    vendor_df[["transaction_id", "verification_status"]],
    on="transaction_id",
    how="left"
)

# Calculate risk scores
risk["duplicate_payment_score"] = risk["duplicate_payment_flag"].fillna(False).astype(int) * 40
risk["high_value_score"] = risk["high_amount_flag"].fillna(False).astype(int) * 25
risk["duplicate_invoice_score"] = risk["duplicate_invoice_flag"].fillna(False).astype(int) * 25
risk["invalid_date_score"] = risk["invalid_date_flag"].fillna(False).astype(int) * 15
risk["unknown_vendor_score"] = risk["verification_status"].eq("Unknown Vendor").astype(int) * 30

# Calculate total risk score
score_columns = [
    "duplicate_payment_score",
    "high_value_score",
    "duplicate_invoice_score",
    "invalid_date_score",
    "unknown_vendor_score"
]

risk["fraud_risk_score"] = risk[score_columns].sum(axis=1).clip(upper=100)

# Risk classification
def classify_risk(score):
    if score >= 70:
        return "High Risk"
    elif score >= 40:
        return "Medium Risk"
    else:
        return "Low Risk"

risk["risk_category"] = risk["fraud_risk_score"].apply(classify_risk)

# Save report
risk.to_csv("Data/fraud_risk_report.csv", index=False)

print("\nUPDATED FRAUD RISK REPORT")
print(risk[["transaction_id", "fraud_risk_score", "risk_category"]])

print("\nFraud risk scoring completed successfully!")