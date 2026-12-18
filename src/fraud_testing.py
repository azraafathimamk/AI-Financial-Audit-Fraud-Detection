import pandas as pd

# Load original transactions
df = pd.read_csv("Data/Raw/transactions.csv")

# Create realistic test scenarios
test_data = pd.DataFrame([
    {
        "transaction_id": "TEST001",
        "vendor": "ABC Traders",
        "amount": 5000,
        "invoice_number": "INV001",
        "transaction_date": "2026-11-01",
        "payment_reference": "PAY001",
        "approval_status": "Approved"
    },
    {
        "transaction_id": "TEST002",
        "vendor": "Unknown Company",
        "amount": 12000,
        "invoice_number": "INV100",
        "transaction_date": "2026-11-06",
        "payment_reference": "PAY100",
        "approval_status": "Approved"
    },
    {
        "transaction_id": "TEST003",
        "vendor": "Global Tech",
        "amount": 75000,
        "invoice_number": "INV101",
        "transaction_date": "2026-11-07",
        "payment_reference": "PAY101",
        "approval_status": "Approved"
    },
    {
        "transaction_id": "TEST004",
        "vendor": "XYZ Services",
        "amount": 8000,
        "invoice_number": "",
        "transaction_date": "2026-11-08",
        "payment_reference": "PAY102",
        "approval_status": "Approved"
    },
    {
        "transaction_id": "TEST005",
        "vendor": "Star Enterprises",
        "amount": 9000,
        "invoice_number": "INV103",
        "transaction_date": "invalid-date",
        "payment_reference": "PAY103",
        "approval_status": "Approved"
    }
])

# Add original transactions to test scenarios
all_tests = pd.concat([df, test_data], ignore_index=True)

# Run detection checks
all_tests["duplicate_invoice"] = all_tests.duplicated(
    subset=["vendor", "invoice_number"],
    keep=False
)

all_tests["duplicate_payment_reference"] = all_tests.duplicated(
    subset=["payment_reference"],
    keep=False
)

all_tests["high_amount"] = all_tests["amount"] > 30000

all_tests["missing_invoice"] = (
    all_tests["invoice_number"].isna()
    | (all_tests["invoice_number"].astype(str).str.strip() == "")
)

dates = pd.to_datetime(all_tests["transaction_date"], errors="coerce")
all_tests["invalid_date"] = dates.isna()

all_tests["potential_alert"] = all_tests[
    [
        "duplicate_invoice",
        "duplicate_payment_reference",
        "high_amount",
        "missing_invoice",
        "invalid_date"
    ]
].any(axis=1)

# Save testing results
all_tests.to_csv("Data/fraud_testing_results.csv", index=False)

print("\nFRAUD SCENARIO TEST RESULTS")
print(all_tests[[
    "transaction_id",
    "duplicate_invoice",
    "duplicate_payment_reference",
    "high_amount",
    "missing_invoice",
    "invalid_date",
    "potential_alert"
]].to_string(index=False))

print("\nTotal transactions tested:", len(all_tests))
print("Potential alerts:", all_tests["potential_alert"].sum())
print("\nFraud scenario testing completed!")