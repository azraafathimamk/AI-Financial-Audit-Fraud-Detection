import streamlit as st
import pandas as pd
import plotly.express as px
from pathlib import Path

# =========================================================
# PAGE SETUP
# =========================================================
st.set_page_config(
    page_title="Financial Audit Dashboard",
    page_icon="📊",
    layout="wide",
    initial_sidebar_state="expanded"
)

BASE_DIR = Path(__file__).resolve().parent
PROJECT_DIR = BASE_DIR.parent if BASE_DIR.name.lower() == "src" else BASE_DIR
DATA_DIR = PROJECT_DIR / "Data"

# =========================================================
# DESIGN / THEME
# =========================================================
st.markdown("""
<style>
    .stApp {
        background: linear-gradient(135deg, #0B1120 0%, #111C32 100%);
        color: #E5E7EB;
    }
    .block-container {
        padding: 2rem 2.2rem 3rem 2.2rem;
        max-width: 100%;
    }
    h1 {
        color: #F8FAFC !important;
        font-weight: 800 !important;
        letter-spacing: -0.5px;
    }
    h2, h3 {
        color: #60A5FA !important;
        font-weight: 700 !important;
    }
    p, label, [data-testid="stMarkdownContainer"] {
        color: #D5DEEA;
    }
    [data-testid="stSidebar"] {
        background: #101827;
        border-right: 1px solid #263B5A;
    }
    [data-testid="stSidebar"] h1,
    [data-testid="stSidebar"] h2,
    [data-testid="stSidebar"] h3 {
        color: #60A5FA !important;
    }
    [data-testid="stMetric"] {
        background: linear-gradient(145deg, #1B2A45, #17243A);
        border: 1px solid #334B70;
        padding: 18px 20px;
        border-radius: 14px;
        box-shadow: 0 5px 18px rgba(0,0,0,0.18);
    }
    [data-testid="stMetricLabel"] {
        color: #B7C7DC !important;
    }
    [data-testid="stMetricValue"] {
        color: #60A5FA !important;
        font-weight: 750 !important;
    }
    [data-testid="stDataFrame"],
    [data-testid="stTable"] {
        border: 1px solid #334B70;
        border-radius: 10px;
        overflow: hidden;
    }
    [data-baseweb="select"] > div,
    [data-baseweb="input"] > div {
        background-color: #17243A !important;
        border: 1px solid #334B70 !important;
        border-radius: 8px !important;
    }
    [data-baseweb="select"] * {
        color: #E5E7EB !important;
    }
    .stDownloadButton button, .stButton button {
        background: #2563EB !important;
        color: #FFFFFF !important;
        border: 0 !important;
        border-radius: 9px !important;
        padding: 0.55rem 1rem !important;
        font-weight: 650 !important;
    }
    .stDownloadButton button:hover, .stButton button:hover {
        background: #1D4ED8 !important;
    }
    hr {
        border-color: #334B70;
    }
    [data-testid="stCaptionContainer"] {
        color: #94A3B8 !important;
    }
    div[data-testid="stAlert"] {
        border-radius: 10px;
    }
    /* Hide the bright Streamlit toolbar/header and keep the app canvas dark. */
    [data-testid="stHeader"], [data-testid="stToolbar"] {
        background: #0B1120 !important;
        color: #E5E7EB !important;
    }
    [data-testid="stDecoration"] { display: none; }
    [data-testid="stDataFrame"] {
        background: #17243A !important;
    }
    /* Improve readability of labels and controls. */
    [data-testid="stSelectbox"] label,
    [data-testid="stMultiSelect"] label,
    [data-testid="stTextInput"] label {
        color: #D5DEEA !important;
    }
    .stPlotlyChart { background: transparent !important; }
    .audit-table-wrap {
        width: 100%;
        max-width: 100%;
        overflow-x: auto;
        overflow-y: hidden;
        border: 1px solid #334B70;
        border-radius: 10px;
        margin: 0.35rem 0 1rem 0;
        background: #17243A;
    }
    .audit-table-wrap table {
        margin: 0 !important;
        color: #E5E7EB !important;
    }
    .audit-table-wrap thead th {
        position: sticky;
        top: 0;
        z-index: 1;
    }
    .audit-table-wrap tbody tr:nth-child(even) td {
        background-color: #1B2A45 !important;
    }
    .audit-table-wrap tbody tr:nth-child(odd) td {
        background-color: #17243A !important;
    }
    /* Keep Streamlit's top chrome consistent with the app background. */
    header[data-testid="stHeader"] {
        background: #0B1120 !important;
    }
    [data-testid="stToolbar"] {
        right: 1rem;
        background: transparent !important;
    }
    /* Improve contrast for Plotly axes and chart backgrounds. */
    .js-plotly-plot .plotly .xtick text,
    .js-plotly-plot .plotly .ytick text,
    .js-plotly-plot .plotly .g-xtitle text,
    .js-plotly-plot .plotly .g-ytitle text {
        fill: #D5DEEA !important;
    }
</style>
""", unsafe_allow_html=True)

# =========================================================
# HELPERS
# =========================================================
px.defaults.template = "plotly_dark"
px.defaults.color_discrete_sequence = ["#6366F1", "#F97316", "#10B981", "#38BDF8", "#EAB308"]

def load_csv(filename, required=False):
    """Load a project CSV. Show a helpful message if it is unavailable."""
    path = DATA_DIR / filename
    if not path.exists():
        if required:
            st.error(
                f"Could not find **{filename}**. "
                f"Please check that this file exists inside: `{DATA_DIR}`"
            )
        return pd.DataFrame()
    try:
        return pd.read_csv(path)
    except Exception as exc:
        st.error(f"Could not read `{filename}`: {exc}")
        return pd.DataFrame()

def show_table(data, height=None):
    """Render a compact HTML table so dark headers/cells stay consistent."""
    if data is None or data.empty:
        st.info("No records to display.")
        return

    display_data = data.copy()
    # Avoid rendering pandas NaN values as the text 'nan'.
    display_data = display_data.astype(object).where(pd.notna(display_data), "")

    styled = (
        display_data.style
        .hide(axis="index")
        .set_properties(**{
            "background-color": "#17243A",
            "color": "#E5E7EB",
            "border": "1px solid #334B70",
            "padding": "10px 12px",
            "text-align": "left",
            "white-space": "nowrap"
        })
        .set_table_styles([
            {"selector": "table", "props": [
                ("border-collapse", "collapse"),
                ("width", "100%"),
                ("min-width", "700px"),
                ("font-size", "14px"),
                ("background-color", "#17243A")
            ]},
            {"selector": "th", "props": [
                ("background-color", "#263B5A"),
                ("color", "#FFFFFF"),
                ("font-weight", "700"),
                ("border", "1px solid #405777"),
                ("padding", "11px 12px"),
                ("text-align", "left"),
                ("white-space", "nowrap")
            ]},
            {"selector": "td", "props": [
                ("border", "1px solid #334B70"),
                ("padding", "10px 12px")
            ]},
            {"selector": "tbody tr:hover td", "props": [
                ("background-color", "#243653")
            ]}
        ])
    )

    # HTML tables avoid the white canvas/header and phantom blank row seen in
    # some Streamlit dataframe renderers. The wrapper scrolls horizontally.
    html = styled.to_html()
    st.markdown(
        '<div class="audit-table-wrap">' + html + '</div>',
        unsafe_allow_html=True
    )

def style_chart(fig, height=420):
    """Apply consistent dark styling, including axis tick and title contrast."""
    fig.update_layout(
        template="plotly_dark",
        paper_bgcolor="#111C32",
        plot_bgcolor="#111C32",
        font=dict(color="#E5E7EB", size=13),
        title_font=dict(color="#60A5FA", size=18),
        legend=dict(font=dict(color="#E5E7EB", size=12)),
        xaxis=dict(
            title_font=dict(color="#D5DEEA", size=13),
            tickfont=dict(color="#D5DEEA", size=12),
            gridcolor="#263B5A", zerolinecolor="#405777"
        ),
        yaxis=dict(
            title_font=dict(color="#D5DEEA", size=13),
            tickfont=dict(color="#D5DEEA", size=12),
            gridcolor="#263B5A", zerolinecolor="#405777"
        ),
        margin=dict(l=35, r=25, t=65, b=55),
        height=height
    )
    return fig

def download_button(label, data, filename, key):
    if data is None:
        return
    csv_bytes = data.to_csv(index=False).encode("utf-8")
    st.download_button(
        label=label,
        data=csv_bytes,
        file_name=filename,
        mime="text/csv",
        key=key
    )

def metric_row(items):
    cols = st.columns(len(items))
    for col, (label, value) in zip(cols, items):
        col.metric(label, value)

# =========================================================
# LOAD PROJECT DATA
# =========================================================
audit_df = load_csv("audit_report.csv", required=True)
raw_df = load_csv("Raw/transactions.csv")
vendor_verification = load_csv("vendor_verification_report.csv")
duplicate_accounts = load_csv("duplicate_bank_accounts.csv")
duplicate_tax_ids = load_csv("duplicate_tax_ids.csv")
duplicate_df = load_csv("duplicate_payment_report.csv")
invoice_df = load_csv("invoice_anomaly_report.csv")
insights_df = load_csv("ai_audit_insights.csv")
fraud_df = load_csv("fraud_risk_report.csv")

# =========================================================
# SIDEBAR NAVIGATION
# =========================================================
st.sidebar.title("📊 FINANCE AUDIT")
st.sidebar.caption("Financial Intelligence & Risk Monitoring")
st.sidebar.divider()
page = st.sidebar.radio(
    "NAVIGATION",
    [
        "Overview",
        "Transaction Audit",
        "Vendor Analysis",
        "Verification & Detection",
        "Fraud Risk & Insights"
    ],
    key="dashboard_navigation"
)
st.sidebar.divider()
st.sidebar.caption("Audit analytics • Sample project")
st.sidebar.caption("Rule-based indicators are not proof of fraud.")

# =========================================================
# PAGE HEADER
# =========================================================
st.title("AI-Powered Financial Audit Dashboard")
st.caption("Financial Intelligence | Transaction Monitoring | Fraud Risk Analytics")

if audit_df.empty:
    st.warning("The audit report is empty or unavailable. Run your audit scripts first.")
    st.stop()

# Derive metrics safely
total_findings = len(audit_df)
duplicate_count = int((audit_df.get("audit_status", pd.Series(dtype=str)) == "Possible Duplicate").sum())
high_value_count = int((audit_df.get("audit_status", pd.Series(dtype=str)) == "High Value").sum())
pending_count = int((audit_df.get("audit_status", pd.Series(dtype=str)) == "Pending Approval").sum())

# =========================================================
# OVERVIEW
# =========================================================
if page == "Overview":
    st.write("Welcome to your financial audit system. Here's the current audit snapshot.")
    metric_row([
        ("Total Findings", total_findings),
        ("Possible Duplicates", duplicate_count),
        ("High-Value Findings", high_value_count),
        ("Pending Approvals", pending_count)
    ])

    st.subheader("Audit Findings Distribution")
    if "audit_status" in audit_df.columns:
        finding_counts = audit_df["audit_status"].value_counts().rename_axis("Finding Type").reset_index(name="Count")
        chart = px.pie(
            finding_counts,
            names="Finding Type",
            values="Count",
            hole=0.58,
            title="Audit Findings by Type"
        )
        chart.update_traces(textinfo="label+percent", textfont_size=13)
        st.plotly_chart(style_chart(chart, 430), use_container_width=True, config={"displayModeBar": False})

    st.subheader("Fraud Risk Snapshot")
    if not fraud_df.empty and "risk_category" in fraud_df.columns:
        total_tx = len(fraud_df)
        high = int((fraud_df["risk_category"] == "High Risk").sum())
        medium = int((fraud_df["risk_category"] == "Medium Risk").sum())
        low = int((fraud_df["risk_category"] == "Low Risk").sum())
        metric_row([
            ("Transactions Analysed", total_tx),
            ("High Risk", high),
            ("Medium Risk", medium),
            ("Low Risk", low)
        ])
        risk_counts = fraud_df["risk_category"].value_counts().rename_axis("Risk Category").reset_index(name="Count")
        risk_chart = px.pie(
            risk_counts,
            names="Risk Category",
            values="Count",
            hole=0.58,
            title="Rule-Based Fraud Risk Classification"
        )
        risk_chart.update_traces(textinfo="label+percent", textfont_size=13)
        st.plotly_chart(style_chart(risk_chart, 400), use_container_width=True, config={"displayModeBar": False})
    else:
        st.info("Fraud risk report is not available yet. Run `src/fraud_risk_scoring.py`.")

    st.subheader("Highest-Risk Transactions")
    if not fraud_df.empty:
        score_col = "fraud_risk_score" if "fraud_risk_score" in fraud_df.columns else (
            "risk_score" if "risk_score" in fraud_df.columns else None
        )
        if score_col:
            top = fraud_df.sort_values(score_col, ascending=False).head(10)
            show_table(top)
            download_button("Download Fraud Risk Snapshot", top, "top_risk_transactions.csv", "download_overview_risk")
        else:
            show_table(fraud_df.head(10))
    else:
        st.info("Fraud risk report is not available yet.")

# =========================================================
# TRANSACTION AUDIT
# =========================================================
elif page == "Transaction Audit":
    st.subheader("Transaction Risk Summary")
    # Start from the complete risk report so every analysed transaction appears.
    if not fraud_df.empty and "transaction_id" in fraud_df.columns:
        transaction_summary = fraud_df.drop_duplicates("transaction_id", keep="first").copy()
    elif "transaction_id" in audit_df.columns:
        transaction_summary = audit_df.drop_duplicates("transaction_id").copy()
    else:
        transaction_summary = audit_df.copy()

    # Add the finding labels for filtering without multiplying transaction rows.
    if "transaction_id" in transaction_summary.columns and "transaction_id" in audit_df.columns and "audit_status" in audit_df.columns:
        finding_lookup = (
            audit_df.groupby("transaction_id")["audit_status"]
            .apply(lambda values: ", ".join(sorted(set(values.dropna().astype(str)))))
            .rename("finding_type")
            .reset_index()
        )
        transaction_summary = transaction_summary.merge(finding_lookup, on="transaction_id", how="left")

    preferred_cols = [
        "transaction_id", "vendor", "amount", "risk_score", "fraud_risk_score",
        "risk_category", "finding_type"
    ]
    summary_cols = [c for c in preferred_cols if c in transaction_summary.columns]
    if summary_cols:
        transaction_summary = transaction_summary[summary_cols].copy()

    col_a, col_b = st.columns(2)
    finding_values = ["All Findings"]
    if "finding_type" in transaction_summary.columns:
        finding_values += sorted({
            item.strip()
            for value in transaction_summary["finding_type"].dropna().astype(str)
            for item in value.split(",") if item.strip()
        })
    elif "audit_status" in audit_df.columns:
        finding_values += sorted(audit_df["audit_status"].dropna().unique().tolist())
    selected_finding = col_a.selectbox("Filter by Finding Type", finding_values)
    risk_values = ["All Risks", "High Risk", "Medium Risk", "Low Risk"]
    selected_risk = col_b.selectbox("Filter by Risk Category", risk_values)

    filtered = transaction_summary.copy()
    if selected_finding != "All Findings":
        if "finding_type" in filtered.columns:
            filtered = filtered[filtered["finding_type"].fillna("").str.contains(selected_finding, regex=False)]
        elif "transaction_id" in filtered.columns and "audit_status" in audit_df.columns:
            ids = audit_df.loc[audit_df["audit_status"] == selected_finding, "transaction_id"].unique()
            filtered = filtered[filtered["transaction_id"].isin(ids)]
    risk_col = "risk_category" if "risk_category" in filtered.columns else None
    if selected_risk != "All Risks" and risk_col:
        filtered = filtered[filtered[risk_col] == selected_risk]

    show_table(filtered)
    download_button("Download Filtered Transaction Summary", filtered, "transaction_risk_summary.csv", "download_transaction_summary")

    st.subheader("Complete Financial Audit Report")
    show_table(audit_df, height=420)
    download_button("Download Complete Audit Report", audit_df, "financial_audit_report.csv", "download_full_audit")

    st.subheader("Top Risky Transactions")
    if not transaction_summary.empty and "risk_score" in transaction_summary.columns:
        top_risky = transaction_summary.sort_values("risk_score", ascending=False).head(10)
        show_table(top_risky)

# =========================================================
# VENDOR ANALYSIS
# =========================================================
elif page == "Vendor Analysis":
    st.subheader("Vendor Spending Analysis")
    if not raw_df.empty and {"vendor", "amount"}.issubset(raw_df.columns):
        vendor_spending = raw_df.groupby("vendor", as_index=False)["amount"].sum().sort_values("amount", ascending=False)
        metric_row([
            ("Vendors", vendor_spending["vendor"].nunique()),
            ("Total Spend", f"₹{vendor_spending['amount'].sum():,.0f}"),
            ("Transactions", len(raw_df))
        ])
        bar = px.bar(
            vendor_spending,
            x="vendor",
            y="amount",
            text="amount",
            title="Total Spending by Vendor",
            labels={"vendor": "Vendor", "amount": "Total Spend (₹)"}
        )
        bar.update_traces(texttemplate="₹%{text:,.0f}", textposition="outside")
        st.plotly_chart(style_chart(bar, 430), use_container_width=True, config={"displayModeBar": False})
        show_table(vendor_spending)
        download_button("Download Vendor Spending", vendor_spending, "vendor_spending.csv", "download_vendor_spending")
    else:
        st.info("Raw transaction data is unavailable or missing vendor/amount columns.")

    st.subheader("Vendor Risk Score")
    if not raw_df.empty and "vendor" in raw_df.columns:
        all_vendors = raw_df[["vendor"]].drop_duplicates()
        if "vendor" in audit_df.columns:
            counts = audit_df.groupby("vendor").size().reset_index(name="Total Findings")
            vendor_risk = all_vendors.merge(counts, on="vendor", how="left")
        else:
            vendor_risk = all_vendors.copy()
            vendor_risk["Total Findings"] = 0
        vendor_risk["Total Findings"] = vendor_risk["Total Findings"].fillna(0).astype(int)

        def classify_vendor_risk(value):
            if value >= 3:
                return "High Risk"
            if value >= 1:
                return "Medium Risk"
            return "Low Risk"

        vendor_risk["Risk Category"] = vendor_risk["Total Findings"].apply(classify_vendor_risk)
        show_table(vendor_risk)
        vendor_chart = px.bar(
            vendor_risk,
            x="vendor",
            y="Total Findings",
            color="Risk Category",
            text="Total Findings",
            title="Audit Findings by Vendor",
            color_discrete_map={
                "High Risk": "#EF4444",
                "Medium Risk": "#F59E0B",
                "Low Risk": "#10B981"
            }
        )
        vendor_chart.update_traces(textposition="outside")
        st.plotly_chart(style_chart(vendor_chart, 400), use_container_width=True, config={"displayModeBar": False})
    else:
        st.info("Vendor risk analysis requires the raw transaction file.")

# =========================================================
# VERIFICATION & DETECTION
# =========================================================
elif page == "Verification & Detection":
    st.subheader("Vendor Verification & Fraud Alerts")
    if not vendor_verification.empty:
        unknown_count = int((vendor_verification.get("verification_status", pd.Series(dtype=str)) == "Unknown Vendor").sum())
        mismatch_count = int((~vendor_verification.get("name_match", pd.Series(dtype=bool)).fillna(False)).sum()) if "name_match" in vendor_verification.columns else 0
        metric_row([
            ("Vendors Checked", len(vendor_verification)),
            ("Unknown Vendors", unknown_count),
            ("Name Mismatches", mismatch_count)
        ])
        st.markdown("**Vendor Verification Report**")
        show_table(vendor_verification)
        c1, c2 = st.columns(2)
        with c1:
            st.markdown("**Duplicate Bank Account Records**")
            show_table(duplicate_accounts)
        with c2:
            st.markdown("**Duplicate Tax ID Records**")
            show_table(duplicate_tax_ids)
    else:
        st.info("Vendor verification report is unavailable. Run `src/vendor_verification.py` first.")

    st.divider()
    st.subheader("Duplicate Payment Detection")
    if not duplicate_df.empty:
        if "duplicate_payment_flag" in duplicate_df.columns:
            flags = duplicate_df["duplicate_payment_flag"].astype(str).str.lower().isin(["true", "1", "yes"])
            flagged = duplicate_df[flags]
        else:
            flagged = pd.DataFrame()
        metric_row([
            ("Transactions Checked", len(duplicate_df)),
            ("Potential Duplicate Alerts", len(flagged))
        ])
        show_table(flagged)
        download_button("Download Duplicate Payment Report", duplicate_df, "duplicate_payment_report.csv", "download_duplicate_report")
    else:
        st.info("Duplicate payment report is unavailable. Run `src/duplicate_payment_detection.py`.")

    st.divider()
    st.subheader("Invoice Anomaly Detection")
    if not invoice_df.empty:
        if "anomaly_flag" in invoice_df.columns:
            anomaly_flags = invoice_df["anomaly_flag"].astype(str).str.lower().isin(["true", "1", "yes"])
            anomalies = invoice_df[anomaly_flags]
        else:
            anomalies = pd.DataFrame()
        metric_row([
            ("Invoices Checked", len(invoice_df)),
            ("Potential Anomalies", len(anomalies))
        ])
        show_table(anomalies)
        download_button("Download Invoice Anomaly Report", invoice_df, "invoice_anomaly_report.csv", "download_invoice_report")
    else:
        st.info("Invoice anomaly report is unavailable. Run `src/invoice_anomaly_detection.py`.")

# =========================================================
# FRAUD RISK & INSIGHTS
# =========================================================
elif page == "Fraud Risk & Insights":
    st.subheader("Fraud Risk Overview")
    if not fraud_df.empty and "risk_category" in fraud_df.columns:
        high = int((fraud_df["risk_category"] == "High Risk").sum())
        medium = int((fraud_df["risk_category"] == "Medium Risk").sum())
        low = int((fraud_df["risk_category"] == "Low Risk").sum())
        metric_row([
            ("Transactions Analysed", len(fraud_df)),
            ("High Risk", high),
            ("Medium Risk", medium),
            ("Low Risk", low)
        ])

        risk_counts = fraud_df["risk_category"].value_counts().rename_axis("Risk Category").reset_index(name="Count")
        risk_chart = px.pie(
            risk_counts,
            names="Risk Category",
            values="Count",
            hole=0.58,
            title="Fraud Risk Distribution",
            color="Risk Category",
            color_discrete_map={
                "High Risk": "#EF4444",
                "Medium Risk": "#F59E0B",
                "Low Risk": "#10B981"
            }
        )
        risk_chart.update_traces(textinfo="label+percent", textfont_size=13)
        st.plotly_chart(style_chart(risk_chart, 420), use_container_width=True, config={"displayModeBar": False})

        score_col = "fraud_risk_score" if "fraud_risk_score" in fraud_df.columns else (
            "risk_score" if "risk_score" in fraud_df.columns else None
        )
        if score_col:
            st.markdown("**Highest-Risk Transactions**")
            top_risk = fraud_df.sort_values(score_col, ascending=False).head(10)
            show_table(top_risk)
            download_button("Download Fraud Risk Report", fraud_df, "fraud_risk_report.csv", "download_fraud_risk")
    else:
        st.info("Fraud risk report is unavailable. Run `src/fraud_risk_scoring.py` first.")

    st.divider()
    st.subheader("Audit Insights")
    if not insights_df.empty:
        show_table(insights_df, height=360)
        download_button("Download Audit Insights", insights_df, "ai_audit_insights.csv", "download_insights")
        st.caption("These explanations are generated by the project's configured rules. They are not independently verified AI conclusions.")
    else:
        st.info("Audit insights are unavailable. Run `src/ai_audit_insights.py`.")

    st.divider()
    st.subheader("Transaction-Level Risk Explanations")
    if not fraud_df.empty and not insights_df.empty and not raw_df.empty:
        if "transaction_id" in fraud_df.columns and "transaction_id" in insights_df.columns and "transaction_id" in raw_df.columns:
            explanation = fraud_df.merge(
                insights_df[[c for c in ["transaction_id", "audit_insight"] if c in insights_df.columns]],
                on="transaction_id",
                how="left"
            )
            raw_lookup = raw_df[[c for c in ["transaction_id", "vendor", "amount"] if c in raw_df.columns]].drop_duplicates("transaction_id")
            explanation = explanation.merge(
                raw_lookup,
                on="transaction_id",
                how="left"
            )
            category_col = "risk_category" if "risk_category" in explanation.columns else None
            if category_col:
                selected = st.selectbox(
                    "Filter explanations by risk",
                    ["All Risks", "High Risk", "Medium Risk", "Low Risk"],
                    key="explanation_risk_filter"
                )
                if selected != "All Risks":
                    explanation = explanation[explanation[category_col] == selected]

            preferred = [
                "transaction_id", "vendor", "amount", "fraud_risk_score",
                "risk_score", "risk_category", "audit_insight"
            ]
            display_cols = [c for c in preferred if c in explanation.columns]
            show_table(explanation[display_cols], height=360)
            download_button("Download Filtered Risk Explanations", explanation[display_cols], "filtered_risk_explanations.csv", "download_explanations")
        else:
            st.warning("A transaction_id column is missing from one of the reports.")
    else:
        st.info("Risk explanations need the fraud risk, insights, and raw transaction reports.")

# =========================================================
# FOOTER
# =========================================================
st.sidebar.divider()
st.sidebar.caption("Built for financial audit learning and portfolio demonstration.")
st.caption(
    "Important: This dashboard uses sample data and illustrative, rule-based risk indicators. "
    "Alerts are not proof of fraud, and vendor details are not externally verified."
)
