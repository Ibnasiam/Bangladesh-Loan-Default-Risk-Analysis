
import streamlit as st
import pandas as pd
import numpy as np
import plotly.express as px
import plotly.graph_objects as go

# --------------------------------------------------
# 1. PAGE CONFIGURATION
# --------------------------------------------------

st.set_page_config(
    page_title="Bangladesh Loan Default Risk Analysis",
    page_icon="🏦",
    layout="wide"
)

st.title("🏦 Bangladesh Loan Default Risk Analysis")
st.caption(
    "An Analytical Study of Loan Default Risk in the Banking Sector of Bangladesh"
)

st.markdown("""
This interactive dashboard presents historical banking sector trends
and a comparative analysis of five selected private commercial banks.
""")

# --------------------------------------------------
# 2. LOAD DATA
# --------------------------------------------------

FILE_PATH = "Bangladesh_Loan_Default_Risk_Data_Collected.xlsx"

@st.cache_data
def load_data():
    sector = pd.read_excel(FILE_PATH, sheet_name="Sector_Annual")
    bank_type = pd.read_excel(FILE_PATH, sheet_name="Sector_Bank_Type")
    banks = pd.read_excel(FILE_PATH, sheet_name="Selected_Banks")
    sources = pd.read_excel(FILE_PATH, sheet_name="Source_Log")

    for df in [sector, bank_type, banks]:
        if "Year" in df.columns:
            df["Year"] = pd.to_numeric(df["Year"], errors="coerce")

    return sector, bank_type, banks, sources


try:
    sector_df, bank_type_df, banks_df, source_df = load_data()
except Exception as e:
    st.error(f"Could not load the Excel dataset: {e}")
    st.stop()

# --------------------------------------------------
# 3. SIDEBAR FILTERS
# --------------------------------------------------

st.sidebar.header("Dashboard Filters")

bank_names = sorted(banks_df["Bank_Name"].dropna().unique())

selected_banks = st.sidebar.multiselect(
    "Select Banks",
    options=bank_names,
    default=bank_names
)

available_years = sorted(
    banks_df["Year"].dropna().astype(int).unique()
)

selected_years = st.sidebar.slider(
    "Select Year Range",
    min_value=int(min(available_years)),
    max_value=int(max(available_years)),
    value=(int(min(available_years)), int(max(available_years)))
)

filtered_banks = banks_df[
    (banks_df["Bank_Name"].isin(selected_banks)) &
    (banks_df["Year"].between(selected_years[0], selected_years[1]))
].copy()

# --------------------------------------------------
# 4. NAVIGATION TABS
# --------------------------------------------------

tab1, tab2, tab3, tab4, tab5 = st.tabs([
    "Sector Overview",
    "Bank Comparison",
    "Financial Indicators",
    "Correlation Analysis",
    "Data Explorer"
])

# --------------------------------------------------
# TAB 1: SECTOR OVERVIEW
# --------------------------------------------------

with tab1:

    st.header("Bangladesh Banking Sector Overview")

    sector_valid = sector_df.dropna(
        subset=["Gross_NPL_Ratio_pct_Calculated"]
    ).sort_values("Year")

    if not sector_valid.empty:

        latest = sector_valid.iloc[-1]
        first = sector_valid.iloc[0]

        c1, c2, c3 = st.columns(3)

        c1.metric(
            "Latest Available NPL Ratio",
            f"{latest['Gross_NPL_Ratio_pct_Calculated']:.2f}%"
        )

        c2.metric(
            "Latest Data Year",
            int(latest["Year"])
        )

        c3.metric(
            "Change Since First Available Year",
            f"{latest['Gross_NPL_Ratio_pct_Calculated'] - first['Gross_NPL_Ratio_pct_Calculated']:.2f} percentage points"
        )

        fig = px.line(
            sector_valid,
            x="Year",
            y="Gross_NPL_Ratio_pct_Calculated",
            markers=True,
            title="Historical NPL Ratio in Bangladesh Banking Sector",
            labels={
                "Year": "Year",
                "Gross_NPL_Ratio_pct_Calculated": "NPL Ratio (%)"
            }
        )

        fig.update_layout(hovermode="x unified")
        st.plotly_chart(fig, use_container_width=True)

    st.subheader("Sector Annual Data")
    st.dataframe(sector_df, use_container_width=True)

    st.info(
        "Sector-level calculated NPL ratio is available only for "
        "the years where total loan data is available."
    )

    st.subheader("NPL Ratio by Bank Type")

    if "Gross_NPL_Ratio_pct_Reported" in bank_type_df.columns:

        type_summary = (
            bank_type_df.groupby("Bank_Type_As_Reported")
            ["Gross_NPL_Ratio_pct_Reported"]
            .mean()
            .reset_index()
        )

        fig = px.bar(
            type_summary,
            x="Bank_Type_As_Reported",
            y="Gross_NPL_Ratio_pct_Reported",
            title="Average Reported NPL Ratio by Bank Type",
            labels={
                "Bank_Type_As_Reported": "Bank Type",
                "Gross_NPL_Ratio_pct_Reported": "Average NPL Ratio (%)"
            }
        )

        st.plotly_chart(fig, use_container_width=True)

    st.caption(
        "Note: Bank type comparison uses reported NPL ratios, "
        "not calculated ratios."
    )

# --------------------------------------------------
# TAB 2: BANK COMPARISON
# --------------------------------------------------

with tab2:

    st.header("Selected Private Commercial Bank Comparison")

    if filtered_banks.empty:
        st.warning("No bank records available for the selected filters.")

    else:

        bank_summary = filtered_banks.groupby("Bank_Name").agg(
            Average_NPL=("Gross_NPL_Ratio_pct_Calculated", "mean"),
            Average_ROA=("ROA_pct_Calculated", "mean"),
            Average_ROE=("ROE_pct_Calculated", "mean"),
            Average_Provision_Coverage=(
                "Provision_Coverage_pct_Calculated", "mean"
            )
        ).reset_index().round(2)

        fig = px.bar(
            bank_summary.sort_values("Average_NPL"),
            x="Bank_Name",
            y="Average_NPL",
            color="Bank_Name",
            title="Average NPL Ratio by Selected Bank",
            labels={
                "Bank_Name": "Bank",
                "Average_NPL": "Average NPL Ratio (%)"
            }
        )

        st.plotly_chart(fig, use_container_width=True)

        fig = px.line(
            filtered_banks.sort_values("Year"),
            x="Year",
            y="Gross_NPL_Ratio_pct_Calculated",
            color="Bank_Name",
            markers=True,
            title="Year-wise NPL Ratio Comparison",
            labels={
                "Year": "Year",
                "Gross_NPL_Ratio_pct_Calculated": "NPL Ratio (%)"
            }
        )

        st.plotly_chart(fig, use_container_width=True)

        st.subheader("Comparative Summary")
        st.dataframe(bank_summary, use_container_width=True)

# --------------------------------------------------
# TAB 3: FINANCIAL INDICATORS
# --------------------------------------------------

with tab3:

    st.header("Financial Performance Indicators")

    if filtered_banks.empty:
        st.warning("No records available for the selected filters.")

    else:

        indicator_options = {
            "ROA": "ROA_pct_Calculated",
            "ROE": "ROE_pct_Calculated",
            "Provision Coverage": "Provision_Coverage_pct_Calculated"
        }

        selected_indicator = st.selectbox(
            "Choose Financial Indicator",
            list(indicator_options.keys())
        )

        indicator_column = indicator_options[selected_indicator]

        indicator_summary = filtered_banks.groupby("Bank_Name")[
            indicator_column
        ].mean().reset_index()

        fig = px.bar(
            indicator_summary,
            x="Bank_Name",
            y=indicator_column,
            color="Bank_Name",
            title=f"Average {selected_indicator} by Bank"
        )

        st.plotly_chart(fig, use_container_width=True)

        fig = px.line(
            filtered_banks.sort_values("Year"),
            x="Year",
            y=indicator_column,
            color="Bank_Name",
            markers=True,
            title=f"{selected_indicator} Trend by Bank"
        )

        st.plotly_chart(fig, use_container_width=True)

        st.subheader("Financial Indicator Summary")

        st.dataframe(
            indicator_summary.round(2),
            use_container_width=True
        )

    st.caption(
        "ROA and ROE are calculated using consistent formulas "
        "for comparative analysis. Provision Coverage is a "
        "calculated indicator used in this study."
    )

# --------------------------------------------------
# TAB 4: CORRELATION ANALYSIS
# --------------------------------------------------

with tab4:

    st.header("Relationship Between Financial Indicators")

    correlation_columns = [
        "Gross_NPL_Ratio_pct_Calculated",
        "ROA_pct_Calculated",
        "ROE_pct_Calculated",
        "Provision_Coverage_pct_Calculated"
    ]

    correlation_labels = {
        "Gross_NPL_Ratio_pct_Calculated": "NPL Ratio",
        "ROA_pct_Calculated": "ROA",
        "ROE_pct_Calculated": "ROE",
        "Provision_Coverage_pct_Calculated": "Provision Coverage"
    }

    corr_data = filtered_banks[correlation_columns].copy()
    corr_data = corr_data.rename(columns=correlation_labels)

    corr_matrix = corr_data.corr()

    fig = px.imshow(
        corr_matrix,
        text_auto=".2f",
        color_continuous_scale="RdBu_r",
        zmin=-1,
        zmax=1,
        aspect="auto",
        title="Correlation Matrix of Financial Indicators"
    )

    st.plotly_chart(fig, use_container_width=True)

    st.subheader("NPL Ratio and Profitability")

    if not filtered_banks.empty:

        fig = px.scatter(
            filtered_banks,
            x="Gross_NPL_Ratio_pct_Calculated",
            y="ROA_pct_Calculated",
            color="Bank_Name",
            hover_data=["Year"],
            title="Relationship Between NPL Ratio and ROA",
            labels={
                "Gross_NPL_Ratio_pct_Calculated": "NPL Ratio (%)",
                "ROA_pct_Calculated": "ROA (%)"
            }
        )

        st.plotly_chart(fig, use_container_width=True)

        fig = px.scatter(
            filtered_banks,
            x="Gross_NPL_Ratio_pct_Calculated",
            y="ROE_pct_Calculated",
            color="Bank_Name",
            hover_data=["Year"],
            title="Relationship Between NPL Ratio and ROE",
            labels={
                "Gross_NPL_Ratio_pct_Calculated": "NPL Ratio (%)",
                "ROE_pct_Calculated": "ROE (%)"
            }
        )

        st.plotly_chart(fig, use_container_width=True)

    st.warning(
        "Correlation indicates association, not causation. "
        "Results are exploratory and based on the selected observations."
    )

# --------------------------------------------------
# TAB 5: DATA EXPLORER
# --------------------------------------------------

with tab5:

    st.header("Explore the Research Dataset")

    dataset_choice = st.selectbox(
        "Select Dataset",
        [
            "Selected Banks",
            "Sector Annual",
            "Sector Bank Type",
            "Source Log"
        ]
    )

    datasets = {
        "Selected Banks": filtered_banks,
        "Sector Annual": sector_df,
        "Sector Bank Type": bank_type_df,
        "Source Log": source_df
    }

    chosen_data = datasets[dataset_choice]

    st.write("Dataset shape:", chosen_data.shape)

    st.dataframe(
        chosen_data,
        use_container_width=True,
        hide_index=True
    )

    csv = chosen_data.to_csv(index=False).encode("utf-8-sig")

    st.download_button(
        label="Download Selected Data as CSV",
        data=csv,
        file_name=f"{dataset_choice.lower().replace(' ', '_')}.csv",
        mime="text/csv"
    )

# --------------------------------------------------
# 6. FOOTER
# --------------------------------------------------

st.divider()

st.markdown("""
**Research Project:** Bangladesh Loan Default Risk Analysis

**Study Coverage:**
- Banking sector historical analysis
- Five selected private commercial banks
- Financial risk indicators and correlation analysis

**Data Source:** Official banking and financial reports
""")

st.caption(
    "Academic research dashboard | Descriptive and exploratory analysis"
)
