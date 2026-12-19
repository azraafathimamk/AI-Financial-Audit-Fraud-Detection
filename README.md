# AI-Powered Financial Audit & Fraud Detection System

## Project Overview
An end-to-end financial audit and fraud-risk screening system built using Python, Pandas, and Streamlit. The project analyses financial transactions, identifies potential irregularities, verifies vendors, and generates risk scores and audit explanations.

## Key Features

- **Vendor Verification:** Identifies unknown vendors and vendor-name mismatches.
- **Duplicate Payment Detection:** Flags repeated invoice numbers, payment references, and vendor-amount combinations.
- **Invoice Anomaly Detection:** Identifies high-value invoices, duplicate invoice numbers, missing invoice numbers, and invalid dates.
- **Fraud Risk Scoring:** Assigns illustrative risk scores and risk categories.
- **Audit Insights:** Generates rule-based explanations for flagged transactions.
- **Fraud Scenario Testing:** Tests detection rules using controlled sample scenarios.
- **Interactive Dashboard:** Displays KPIs, charts, transaction-level findings, filters, and downloadable reports.

## Technology Stack

- Python
- Pandas
- NumPy
- Streamlit
- Plotly
- VS Code

## Project Structure

```text
AI-financial-audit/
│
├── Data/
│   ├── Raw/
│   │   └── transactions.csv
│   ├── Vendor/
│   │   └── vendor_master.csv
│   ├── audit_report.csv
│   ├── duplicate_payment_report.csv
│   ├── invoice_anomaly_report.csv
│   ├── fraud_risk_report.csv
│   ├── ai_audit_insights.csv
│   └── fraud_testing_results.csv
│
├── src/
│   ├── dashboard.py
│   ├── vendor_verification.py
│   ├── duplicate_payment_detection.py
│   ├── invoice_anomaly_detection.py
│   ├── fraud_risk_scoring.py
│   ├── ai_audit_insights.py
│   └── fraud_testing.py
│
└── README.md
```

## Installation and Setup

1. Clone this repository:

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
```

2. Navigate to the project directory:

```bash
cd AI-financial-audit
```

3. Install the required packages:

```bash
pip install pandas numpy matplotlib seaborn streamlit plotly
```

4. Run the detection scripts in this order:

```bash
python src/vendor_verification.py
python src/duplicate_payment_detection.py
python src/invoice_anomaly_detection.py
python src/fraud_risk_scoring.py
python src/ai_audit_insights.py
python src/fraud_testing.py
```

5. Launch the dashboard:

```bash
streamlit run src/dashboard.py
```

## Risk Classification

| Risk Score | Classification |
|---|---|
| 0–39 | Low Risk |
| 40–69 | Medium Risk |
| 70–100 | High Risk |

## Important Disclaimer

This is an educational portfolio project using sample financial data. Detection results are potential audit indicators and do not establish fraud. Risk scores and thresholds are illustrative and have not been statistically validated. Audit findings require human investigation.

## Future Enhancements

- Machine learning-based anomaly detection.
- Vendor ID and bank-account verification.
- Advanced financial analytics.
- Improved dashboard design and reporting.
- Automated audit report generation.

## Author

Created as a financial analytics and audit portfolio project to demonstrate Python, data analysis, financial controls, and dashboard development.