
import streamlit as st
import pandas as pd
import numpy as np
import plotly.express as px
import plotly.graph_objects as go

# =========================================================
# 1. PAGE CONFIGURATION
# =========================================================

st.set_page_config(
    page_title="Bangladesh Banking Analytics",
    page_icon="🏦",
    layout="wide",
    initial_sidebar_state="expanded"
)

# =========================================================
# 2. CUSTOM DESIGN / CSS
# =========================================================

st.markdown("""
<style>

@import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&display=swap');

html, body, [class*="css"] {
    font-family: 'Inter', sans-serif;
}

.stApp {
    background-color: #F5F7FB;
}

[data-testid="stSidebar"] {
    background: linear-gradient(180deg, #10243A 0%, #183B56 100%);
}

[data-testid="stSidebar"] * {
    color: #FFFFFF !important;
}

[data-testid="stSidebar"] [data-testid="stRadio"] label {
    padding: 8px 12px;
    border-radius: 8px;
}

.main-title {
    font-size: 32px;
    font-weight: 800;
    color: #142B45;
    margin-bottom: 2px;
}

.subtitle {
    font-size: 14px;
    color: #748196;
    margin-bottom: 25px;
}

.section-title {
    color: #142B45;
    font-size: 22px;
    font-weight: 700;
    margin-top: 15px;
}

.kpi-card {
    background: #FFFFFF;
    border: 1px solid #E5EAF1;
    border-radius: 13px;
    padding: 19px;
    box-shadow: 0 3px 12px rgba(20,43,69,0.04);
    min-height: 112px;
}

.kpi-label {
    font-size: 12px;
    color: #778399;
    font-weight: 600;
    margin-bottom: 10px;
}

.kpi-value {
    font-size: 27px;
    color: #142B45;
    font-weight: 800;
}

.kpi-note {
    font-size: 11px;
    color: #8490A3;
    margin-top: 5px;
}

.insight-card {
    background: #EAF1F8;
    border-left: 4px solid #2D638B;
    border-radius: 8px;
    padding: 15px 18px;
    color: #263D55;
    margin: 12px 0;
    font-size: 13px;
}

.footer {
    text-align: center;
    color: #8490A3;
    font-size: 11px;
    padding: 25px 0;
}

div[data-testid="stMetric"] {
    background: white;
    border: 1px solid #E5EAF1;
    border-radius: 12px;
    padding: 15px;
}

</style>
""", unsafe_allow_html=True)

# =========================================================
# 3. LOAD DATA
# =========================================================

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
    st.error(f"Dataset loading error: {e}")
    st.info("Please verify the Excel filename and worksheet names.")
    st.stop()


# =========================================================
# 4. HELPER FUNCTIONS
# =========================================================

def get_numeric(df, column):

    if column in df.columns:
        return pd.to_numeric(df[column], errors="coerce")

    return pd.Series(np.nan, index=df.index)


def make_kpi(label, value, note):

    st.markdown(f"""
    <div class="kpi-card">
        <div class="kpi-label">{label}</div>
        <div class="kpi-value">{value}</div>
        <div class="kpi-note">{note}</div>
    </div>
    """, unsafe_allow_html=True)


def chart_style(fig):

    fig.update_layout(
        template="plotly_white",
        font=dict(
            family="Inter",
            color="#334155",
            size=12
        ),
        title_font=dict(size=17, color="#142B45"),
        plot_bgcolor="#FFFFFF",
        paper_bgcolor="#FFFFFF",
        margin=dict(l=20, r=20, t=65, b=25),
        legend=dict(
            orientation="h",
            yanchor="bottom",
            y=1.02,
            xanchor="left",
            x=0
        )
    )

    fig.update_xaxes(showgrid=False)
    fig.update_yaxes(gridcolor="#E9EDF3")

    return fig


def show_insight(message):

    st.markdown(
        f'<div class="insight-card">💡 <b>Research Insight:</b> {message}</div>',
        unsafe_allow_html=True
    )


# =========================================================
# 5. SIDEBAR NAVIGATION AND FILTERS
# =========================================================

with st.sidebar:

    st.markdown("## 🏦 BANKING ANALYTICS")
    st.caption("Research & Risk Intelligence")

    st.divider()

    page = st.radio(
        "NAVIGATION",
        [
            "Executive Overview",
            "Banking Sector",
            "Bank Comparison",
            "Financial Performance",
            "Risk Relationships",
            "Data & Research"
        ]
    )

    st.divider()

    st.markdown("### DATA FILTERS")

    all_banks = sorted(banks_df["Bank_Name"].dropna().unique())

    selected_banks = st.multiselect(
        "Select Banks",
        options=all_banks,
        default=all_banks
    )

    years = sorted(
        banks_df["Year"].dropna().astype(int).unique()
    )

    year_range = st.slider(
        "Select Year Range",
        min_value=int(min(years)),
        max_value=int(max(years)),
        value=(int(min(years)), int(max(years)))
    )

    st.divider()

    st.caption("Study Period")
    st.markdown("**Sector:** 2015–2025")
    st.markdown("**Selected Banks:** 2019–2024")
    st.caption("Academic Research Dashboard")


filtered_banks = banks_df[
    (banks_df["Bank_Name"].isin(selected_banks)) &
    (banks_df["Year"].between(year_range[0], year_range[1]))
].copy()

# =========================================================
# 6. HEADER
# =========================================================

st.markdown(
    '<div class="main-title">Bangladesh Loan Default Risk Analysis</div>',
    unsafe_allow_html=True
)

st.markdown(
    '<div class="subtitle">Banking Sector Trends, Comparative Performance & Financial Risk Indicators</div>',
    unsafe_allow_html=True
)

# =========================================================
# PAGE 1: EXECUTIVE OVERVIEW
# =========================================================

if page == "Executive Overview":

    st.markdown("## Executive Overview")

    sector_valid = sector_df.dropna(
        subset=["Gross_NPL_Ratio_pct_Calculated"]
    ).sort_values("Year")

    latest = sector_valid.iloc[-1] if not sector_valid.empty else None

    if not filtered_banks.empty:

        avg_npl = get_numeric(
            filtered_banks, "Gross_NPL_Ratio_pct_Calculated"
        ).mean()

        avg_roa = get_numeric(
            filtered_banks, "ROA_pct_Calculated"
        ).mean()

        avg_roe = get_numeric(
            filtered_banks, "ROE_pct_Calculated"
        ).mean()

        avg_pc = get_numeric(
            filtered_banks, "Provision_Coverage_pct_Calculated"
        ).mean()

    else:
        avg_npl = avg_roa = avg_roe = avg_pc = np.nan

    c1, c2, c3, c4 = st.columns(4)

    with c1:
        make_kpi(
            "LATEST SECTOR NPL",
            f"{latest['Gross_NPL_Ratio_pct_Calculated']:.2f}%"
            if latest is not None else "N/A",
            f"Year {int(latest['Year'])}" if latest is not None else "Unavailable"
        )

    with c2:
        make_kpi(
            "AVERAGE BANK NPL",
            f"{avg_npl:.2f}%" if pd.notna(avg_npl) else "N/A",
            "Selected banks and years"
        )

    with c3:
        make_kpi(
            "AVERAGE ROA",
            f"{avg_roa:.2f}%" if pd.notna(avg_roa) else "N/A",
            "Calculated profitability indicator"
        )

    with c4:
        make_kpi(
            "AVERAGE ROE",
            f"{avg_roe:.2f}%" if pd.notna(avg_roe) else "N/A",
            "Calculated profitability indicator"
        )

    st.write("")

    left, right = st.columns([1.65, 1])

    with left:

        st.markdown("### Banking Sector NPL Trend")

        if not sector_valid.empty:

            fig = px.area(
                sector_valid,
                x="Year",
                y="Gross_NPL_Ratio_pct_Calculated",
                markers=True,
                labels={
                    "Year": "Year",
                    "Gross_NPL_Ratio_pct_Calculated": "NPL Ratio (%)"
                }
            )

            fig.update_traces(
                line_color="#2563A6",
                fillcolor="rgba(37,99,166,0.12)"
            )

            st.plotly_chart(
                chart_style(fig),
                use_container_width=True
            )

    with right:

        st.markdown("### Selected Bank Risk")

        if not filtered_banks.empty:

            risk_summary = filtered_banks.groupby("Bank_Name")[
                "Gross_NPL_Ratio_pct_Calculated"
            ].mean().reset_index()

            fig = px.bar(
                risk_summary.sort_values(
                    "Gross_NPL_Ratio_pct_Calculated"
                ),
                x="Gross_NPL_Ratio_pct_Calculated",
                y="Bank_Name",
                orientation="h",
                color="Gross_NPL_Ratio_pct_Calculated",
                color_continuous_scale="Blues",
                labels={
                    "Gross_NPL_Ratio_pct_Calculated": "Average NPL (%)",
                    "Bank_Name": "Bank"
                }
            )

            st.plotly_chart(
                chart_style(fig),
                use_container_width=True
            )

    show_insight(
        "The sector-level NPL trend and selected-bank indicators provide "
        "two different perspectives on banking sector credit risk. "
        "The selected banks do not represent the entire banking sector."
    )

    st.markdown("### Selected Bank Financial Snapshot")

    if not filtered_banks.empty:

        snapshot = filtered_banks.groupby("Bank_Name").agg(
            Average_NPL=("Gross_NPL_Ratio_pct_Calculated", "mean"),
            Average_ROA=("ROA_pct_Calculated", "mean"),
            Average_ROE=("ROE_pct_Calculated", "mean"),
            Average_Provision_Coverage=(
                "Provision_Coverage_pct_Calculated", "mean"
            )
        ).round(2)

        st.dataframe(snapshot, use_container_width=True)

    else:
        st.warning("Select at least one bank.")

# =========================================================
# PAGE 2: BANKING SECTOR
# =========================================================

elif page == "Banking Sector":

    st.markdown("## Bangladesh Banking Sector Analysis")

    sector_valid = sector_df.dropna(
        subset=["Gross_NPL_Ratio_pct_Calculated"]
    ).sort_values("Year")

    st.markdown("### Historical NPL Ratio")

    fig = px.line(
        sector_valid,
        x="Year",
        y="Gross_NPL_Ratio_pct_Calculated",
        markers=True,
        text="Gross_NPL_Ratio_pct_Calculated",
        labels={
            "Gross_NPL_Ratio_pct_Calculated": "NPL Ratio (%)",
            "Year": "Year"
        }
    )

    fig.update_traces(
        line=dict(color="#1D5D90", width=3),
        marker=dict(size=9),
        texttemplate="%{text:.2f}%",
        textposition="top center"
    )

    st.plotly_chart(chart_style(fig), use_container_width=True)

    if len(sector_valid) >= 2:

        first = sector_valid.iloc[0]
        last = sector_valid.iloc[-1]

        show_insight(
            f"The available calculated NPL ratio increased from "
            f"{first['Gross_NPL_Ratio_pct_Calculated']:.2f}% in "
            f"{int(first['Year'])} to "
            f"{last['Gross_NPL_Ratio_pct_Calculated']:.2f}% in "
            f"{int(last['Year'])}. This is a descriptive trend."
        )

    st.markdown("### NPL Ratio by Bank Type")

    if "Gross_NPL_Ratio_pct_Reported" in bank_type_df.columns:

        type_summary = bank_type_df.groupby(
            "Bank_Type_As_Reported"
        )["Gross_NPL_Ratio_pct_Reported"].mean().reset_index()

        fig = px.bar(
            type_summary,
            x="Bank_Type_As_Reported",
            y="Gross_NPL_Ratio_pct_Reported",
            color="Bank_Type_As_Reported",
            labels={
                "Bank_Type_As_Reported": "Bank Type",
                "Gross_NPL_Ratio_pct_Reported": "Average Reported NPL (%)"
            }
        )

        st.plotly_chart(chart_style(fig), use_container_width=True)

    st.info(
        "Bank-type comparison uses reported NPL ratios because "
        "category-level total loan data is unavailable."
    )

    with st.expander("View Sector Annual Dataset"):
        st.dataframe(sector_df, use_container_width=True)

    with st.expander("View Bank Type Dataset"):
        st.dataframe(bank_type_df, use_container_width=True)

# =========================================================
# PAGE 3: BANK COMPARISON
# =========================================================

elif page == "Bank Comparison":

    st.markdown("## Comparative Analysis of Selected Banks")

    if filtered_banks.empty:

        st.warning("No data available for the selected filters.")

    else:

        st.markdown("### NPL Ratio Comparison")

        fig = px.line(
            filtered_banks.sort_values("Year"),
            x="Year",
            y="Gross_NPL_Ratio_pct_Calculated",
            color="Bank_Name",
            markers=True,
            labels={
                "Year": "Year",
                "Gross_NPL_Ratio_pct_Calculated": "NPL Ratio (%)",
                "Bank_Name": "Bank"
            }
        )

        st.plotly_chart(chart_style(fig), use_container_width=True)

        st.markdown("### Average NPL Ranking")

        npl_summary = filtered_banks.groupby("Bank_Name")[
            "Gross_NPL_Ratio_pct_Calculated"
        ].mean().reset_index().sort_values(
            "Gross_NPL_Ratio_pct_Calculated"
        )

        fig = px.bar(
            npl_summary,
            x="Gross_NPL_Ratio_pct_Calculated",
            y="Bank_Name",
            orientation="h",
            color="Gross_NPL_Ratio_pct_Calculated",
            color_continuous_scale="Blues",
            labels={
                "Gross_NPL_Ratio_pct_Calculated": "Average NPL (%)",
                "Bank_Name": "Bank"
            }
        )

        st.plotly_chart(chart_style(fig), use_container_width=True)

        st.markdown("### Comparative Statistics")

        comparison = filtered_banks.groupby("Bank_Name").agg(
            Mean=("Gross_NPL_Ratio_pct_Calculated", "mean"),
            Median=("Gross_NPL_Ratio_pct_Calculated", "median"),
            Minimum=("Gross_NPL_Ratio_pct_Calculated", "min"),
            Maximum=("Gross_NPL_Ratio_pct_Calculated", "max"),
            Standard_Deviation=("Gross_NPL_Ratio_pct_Calculated", "std")
        ).round(2)

        st.dataframe(comparison, use_container_width=True)

# =========================================================
# PAGE 4: FINANCIAL PERFORMANCE
# =========================================================

elif page == "Financial Performance":

    st.markdown("## Financial Performance Analysis")

    if filtered_banks.empty:

        st.warning("No data available for selected filters.")

    else:

        indicators = {
            "Return on Assets (ROA)": "ROA_pct_Calculated",
            "Return on Equity (ROE)": "ROE_pct_Calculated",
            "Provision Coverage": "Provision_Coverage_pct_Calculated"
        }

        selected_indicator = st.selectbox(
            "Choose Financial Indicator",
            list(indicators.keys())
        )

        col = indicators[selected_indicator]

        indicator_data = filtered_banks.dropna(subset=[col])

        if not indicator_data.empty:

            summary = indicator_data.groupby("Bank_Name")[
                col
            ].mean().reset_index()

            fig = px.bar(
                summary,
                x="Bank_Name",
                y=col,
                color="Bank_Name",
                labels={
                    "Bank_Name": "Bank",
                    col: selected_indicator
                }
            )

            st.plotly_chart(chart_style(fig), use_container_width=True)

            fig = px.line(
                indicator_data.sort_values("Year"),
                x="Year",
                y=col,
                color="Bank_Name",
                markers=True
            )

            st.plotly_chart(chart_style(fig), use_container_width=True)

            st.dataframe(summary.round(2), use_container_width=True)

        else:

            st.info("No available observations for this indicator.")

    show_insight(
        "ROA and ROE are calculated using consistent formulas "
        "in this study. Provision Coverage is a calculated indicator "
        "and should not automatically be interpreted as a regulatory "
        "provision adequacy ratio."
    )

# =========================================================
# PAGE 5: RISK RELATIONSHIPS
# =========================================================

elif page == "Risk Relationships":

    st.markdown("## Relationship Between Financial Indicators")

    corr_cols = [
        "Gross_NPL_Ratio_pct_Calculated",
        "ROA_pct_Calculated",
        "ROE_pct_Calculated",
        "Provision_Coverage_pct_Calculated"
    ]

    corr_labels = {
        "Gross_NPL_Ratio_pct_Calculated": "NPL Ratio",
        "ROA_pct_Calculated": "ROA",
        "ROE_pct_Calculated": "ROE",
        "Provision_Coverage_pct_Calculated": "Provision Coverage"
    }

    if not filtered_banks.empty:

        corr_data = filtered_banks[corr_cols].rename(
            columns=corr_labels
        )

        corr_matrix = corr_data.corr()

        fig = px.imshow(
            corr_matrix,
            text_auto=".2f",
            color_continuous_scale="RdBu_r",
            zmin=-1,
            zmax=1,
            aspect="auto",
            title="Correlation Matrix"
        )

        st.plotly_chart(chart_style(fig), use_container_width=True)

        st.markdown("### NPL Ratio vs Profitability")

        left, right = st.columns(2)

        with left:

            fig = px.scatter(
                filtered_banks,
                x="Gross_NPL_Ratio_pct_Calculated",
                y="ROA_pct_Calculated",
                color="Bank_Name",
                hover_data=["Year"],
                trendline="ols",
                labels={
                    "Gross_NPL_Ratio_pct_Calculated": "NPL Ratio (%)",
                    "ROA_pct_Calculated": "ROA (%)"
                }
            )

            st.plotly_chart(chart_style(fig), use_container_width=True)

        with right:

            fig = px.scatter(
                filtered_banks,
                x="Gross_NPL_Ratio_pct_Calculated",
                y="ROE_pct_Calculated",
                color="Bank_Name",
                hover_data=["Year"],
                trendline="ols",
                labels={
                    "Gross_NPL_Ratio_pct_Calculated": "NPL Ratio (%)",
                    "ROE_pct_Calculated": "ROE (%)"
                }
            )

            st.plotly_chart(chart_style(fig), use_container_width=True)

        st.warning(
            "Correlation shows statistical association, not causation. "
            "The analysis is exploratory and based on a limited number "
            "of bank-year observations."
        )

    else:

        st.warning("Select at least one bank to view relationships.")

# =========================================================
# PAGE 6: DATA & RESEARCH
# =========================================================

elif page == "Data & Research":

    st.markdown("## Data Explorer & Research Information")

    data_tab, source_tab, finding_tab, limitation_tab = st.tabs([
        "Data Explorer",
        "Source Log",
        "Research Findings",
        "Limitations"
    ])

    with data_tab:

        dataset_name = st.selectbox(
            "Select Dataset",
            [
                "Selected Banks",
                "Sector Annual",
                "Sector Bank Type"
            ]
        )

        dataset_map = {
            "Selected Banks": filtered_banks,
            "Sector Annual": sector_df,
            "Sector Bank Type": bank_type_df
        }

        chosen_data = dataset_map[dataset_name]

        st.write(f"Records: {chosen_data.shape[0]} | Columns: {chosen_data.shape[1]}")

        st.dataframe(
            chosen_data,
            use_container_width=True,
            hide_index=True
        )

        csv = chosen_data.to_csv(index=False).encode("utf-8-sig")

        st.download_button(
            "⬇ Download Dataset (CSV)",
            data=csv,
            file_name=f"{dataset_name.lower().replace(' ', '_')}.csv",
            mime="text/csv"
        )

    with source_tab:

        st.markdown("### Research Data Sources")
        st.dataframe(source_df, use_container_width=True)

        source_csv = source_df.to_csv(index=False).encode("utf-8-sig")

        st.download_button(
            "⬇ Download Source Log",
            data=source_csv,
            file_name="research_source_log.csv",
            mime="text/csv"
        )

    with finding_tab:

        st.markdown("### Major Research Findings")

        findings = [
            "The available sector-level calculated NPL ratio increased from 7.66% in 2020 to 30.60% in 2025.",
            "Eastern Bank PLC recorded the lowest average NPL ratio among the five selected banks.",
            "Dutch-Bangla Bank PLC recorded the highest average NPL ratio among the five selected banks.",
            "NPL ratio showed negative correlations with ROA (-0.40) and ROE (-0.31) in the full selected-bank dataset.",
            "ROA and ROE showed a strong positive correlation (0.93).",
            "NPL ratio and Provision Coverage showed a negative correlation (-0.61)."
        ]

        for i, finding in enumerate(findings, 1):
            st.markdown(f"**{i}.** {finding}")

        st.caption(
            "Correlation values above refer to the complete 30-observation "
            "analysis, not necessarily the currently selected filter."
        )

    with limitation_tab:

        st.markdown("### Research Limitations")

        limitations = [
            "Sector-level NPL ratio for 2015–2019 could not be calculated due to unavailable total loan data.",
            "Bank-type total loan data was unavailable, so reported NPL ratios were used.",
            "The selected-bank analysis covers five private commercial banks only.",
            "Some NPL and provision figures may use Solo basis while some financial indicators may use Consolidated basis.",
            "Reported and calculated ROA and ROE may differ due to reporting definitions or adjustments.",
            "The study has only 30 bank-year observations, so correlation findings should be interpreted cautiously.",
            "Changes in Bangladesh Bank regulations and loan classification policies may affect comparability over time."
        ]

        for i, item in enumerate(limitations, 1):
            st.markdown(f"**{i}.** {item}")

# =========================================================
# 7. FOOTER
# =========================================================

st.divider()

st.markdown("""
<div class="footer">
    <b>Bangladesh Loan Default Risk Analysis</b><br>
    Academic Research Project | Banking Sector Analysis<br>
    Data-driven research using Python, Pandas and Plotly
</div>
""", unsafe_allow_html=True)
