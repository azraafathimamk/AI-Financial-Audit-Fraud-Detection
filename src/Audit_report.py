import pandas as pd

# Load financial transactions
df = pd.read_csv("Data/Raw/transactions.csv")

# Identify possible duplicate transactions
duplicates = df[df.duplicated(
    subset=["invoice_number", "payment_reference"],
    keep=False
)].copy()

# Add audit status
duplicates["audit_status"] = "Possible Duplicate"

# Identify high-value transactions
high_value = df[df["amount"] > 30000].copy()

high_value["audit_status"] = "High Value"
# Identify transactions pending approval
pending = df[df["approval_status"] == "Pending"].copy()

pending["audit_status"] = "Pending Approval"

# Combine audit findings
audit_report = pd.concat(
    [duplicates, high_value, pending],
    ignore_index=True
)

# Calculate risk score
risk_scores = {
    "Possible Duplicate": 50,
    "High Value": 30,
    "Pending Approval": 20
}

audit_report["risk_score"] = audit_report["audit_status"].map(risk_scores)
# Calculate total risk score for each transaction
transaction_risk = audit_report.groupby("transaction_id")["risk_score"].sum()

print("\nCOMBINED TRANSACTION RISK SCORES")
print(transaction_risk)
# Classify transaction risk
def classify_risk(score):
    if score >= 70:
        return "High Risk"
    elif score >= 40:
        return "Medium Risk"
    else:
        return "Low Risk"

risk_category = transaction_risk.apply(classify_risk)
audit_report["combined_risk_score"] = audit_report["transaction_id"].map(transaction_risk)

audit_report["risk_category"] = audit_report["transaction_id"].map(risk_category)

print("\nTRANSACTION RISK CATEGORIES")
print(risk_category)
# Save audit report
audit_report.to_csv(
    "Data/audit_report.csv",
    index=False
)

print("Audit report created successfully!")
print(audit_report)