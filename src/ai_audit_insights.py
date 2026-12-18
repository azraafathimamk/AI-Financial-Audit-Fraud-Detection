import pandas as pd

# Load fraud risk report
risk_df = pd.read_csv("Data/fraud_risk_report.csv")

# Load detection reports
duplicate_df = pd.read_csv("Data/duplicate_payment_report.csv")
invoice_df = pd.read_csv("Data/invoice_anomaly_report.csv")
vendor_df = pd.read_csv("Data/vendor_verification_report.csv")

# Match reports using transaction ID
insights = risk_df[["transaction_id", "fraud_risk_score", "risk_category"]].copy()

insights = insights.merge(
    duplicate_df[["transaction_id", "duplicate_payment_flag"]],
    on="transaction_id",
    how="left"
)

insights = insights.merge(
    invoice_df[[
        "transaction_id",
        "high_amount_flag",
        "duplicate_invoice_flag",
        "missing_invoice_flag",
        "invalid_date_flag"
    ]],
    on="transaction_id",
    how="left"
)

insights = insights.merge(
    vendor_df[["transaction_id", "verification_status"]],
    on="transaction_id",
    how="left"
)

# Generate audit explanations
def generate_insight(row):
    reasons = []

    if row["duplicate_payment_flag"]:
        reasons.append("Potential duplicate payment detected")

    if row["high_amount_flag"]:
        reasons.append("Invoice amount exceeds the configured threshold")

    if row["duplicate_invoice_flag"]:
        reasons.append("Duplicate invoice number detected")

    if row["missing_invoice_flag"]:
        reasons.append("Invoice number is missing")

    if row["invalid_date_flag"]:
        reasons.append("Invalid transaction date detected")

    if row["verification_status"] == "Unknown Vendor":
        reasons.append("Vendor is not present in the approved vendor database")

    if not reasons:
        return "No configured audit indicators detected"

    return "; ".join(reasons)

insights["audit_insight"] = insights.apply(generate_insight, axis=1)

# Save audit insights
insights.to_csv("Data/ai_audit_insights.csv", index=False)

print("\nAI-POWERED AUDIT INSIGHTS")
print(insights)

print("\nAudit insights generated successfully!")