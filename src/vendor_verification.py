import pandas as pd

# Load datasets
transactions = pd.read_csv("Data/Raw/transactions.csv")
vendors = pd.read_csv("Data/Vendor/vendor_master.csv")

# Check vendor names against approved vendor records
verification = transactions.merge(
    vendors,
    left_on="vendor",
    right_on="vendor_name",
    how="left"
)

# Check 1: Unknown vendors
verification["verification_status"] = verification["vendor_id"].apply(
    lambda x: "Unknown Vendor" if pd.isna(x) else "Verified Vendor"
)

# Check 2: Duplicate bank accounts
duplicate_accounts = vendors[
    vendors.duplicated(subset=["bank_account"], keep=False)
]

# Check 3: Duplicate tax IDs
duplicate_tax_ids = vendors[
    vendors.duplicated(subset=["tax_id"], keep=False)
]

# Check 4: Vendor name mismatches
verification["name_match"] = verification["vendor"].eq(
    verification["vendor_name"]
)

# Save reports
verification.to_csv(
    "Data/vendor_verification_report.csv",
    index=False
)

duplicate_accounts.to_csv(
    "Data/duplicate_bank_accounts.csv",
    index=False
)

duplicate_tax_ids.to_csv(
    "Data/duplicate_tax_ids.csv",
    index=False
)

print("\nVENDOR VERIFICATION REPORT")
print(verification[[
    "transaction_id",
    "vendor",
    "verification_status",
    "name_match"
]])

print("\nDuplicate bank accounts:", len(duplicate_accounts))
print("Duplicate tax IDs:", len(duplicate_tax_ids))

print("\nVendor verification completed!")