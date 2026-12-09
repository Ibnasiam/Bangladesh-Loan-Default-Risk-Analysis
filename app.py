import streamlit as st
import pandas as pd
import numpy as np
import plotly.express as px
import plotly.graph_objects as go

st.set_page_config(
    page_title="Bangladesh Banking Risk | Research Dashboard",
    page_icon="🏦",
    layout="wide",
    initial_sidebar_state="expanded"
)

# --------------------------- Editorial Emerald & Charcoal Theme ---------------------------
CHARCOAL = "#18181B"     # Primary headings & dark ink
INK      = "#27272A"     # Body text
MUTED    = "#64748B"     # Secondary / caption text
EMERALD  = "#0F5132"     # Primary brand accent (deep forest green)
TEAL     = "#0D7A67"     # Secondary accent
COPPER   = "#C25E28"     # Warm contrast accent
OCHRE    = "#B78328"     # Highlight / gold-ochre accent
BG       = "#F6F7F5"     # Clean warm alabaster canvas
SURFACE  = "#FFFFFF"     # Pure white elevated cards
BORDER   = "#E4E6E1"     # Subtle hairline border

SERIES_COLORS = [
    "#0F5132",  # Forest Emerald
    "#C25E28",  # Warm Copper
    "#0D7A67",  # Deep Jade
    "#B78328",  # Ochre Gold
    "#6D4C7D",  # Muted Plum
    "#4B5563",  # Slate Graphite
]

st.markdown(f"""
<style>
@import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700&family=Plus+Jakarta+Sans:wght@600;700;800&display=swap');

html, body, [class*="css"] {{
    font-family: 'Inter', -apple-system, BlinkMacSystemFont, sans-serif;
    font-variant-numeric: tabular-nums;
}}

.stApp {{
    background-color: {BG};
    color: {INK};
}}

/* Clean Light Sidebar */
[data-testid="stSidebar"] {{
    background-color: {SURFACE};
    border-right: 1px solid {BORDER};
}}
[data-testid="stSidebar"] * {{
    color: {INK};
}}
[data-testid="stSidebar"] .sidebar-brand {{
    padding: 0.4rem 0 0.2rem;
}}
[data-testid="stSidebar"] .sidebar-brand h3 {{
    font-family: 'Plus Jakarta Sans', sans-serif;
    font-weight: 800;
    font-size: 1.05rem;
    color: {CHARCOAL};
    letter-spacing: -0.01em;
    margin: 0;
}}
[data-testid="stSidebar"] .sidebar-brand p {{
    font-size: 0.68rem;
    font-weight: 700;
    letter-spacing: 0.12em;
    color: {EMERALD};
    text-transform: uppercase;
    margin: 0.2rem 0 0;
}}

/* Styled Sidebar Radio Navigation */
[data-testid="stSidebar"] div[role="radiogroup"] > label {{
    background: transparent;
    border-radius: 9px;
    padding: 0.45rem 0.7rem;
    margin-bottom: 0.18rem;
    border: 1px solid transparent;
    transition: all 0.16s ease;
}}
[data-testid="stSidebar"] div[role="radiogroup"] > label:hover {{
    background: #F0F4F2;
    border-color: #DCE6E0;
}}
[data-testid="stSidebar"] div[role="radiogroup"] > label[data-checked="true"],
[data-testid="stSidebar"] div[role="radiogroup"] > label:has(input:checked) {{
    background: #E9F3EE;
    border-color: #C5DFD2;
    font-weight: 600;
}}

/* Hero Banner (Deep Forest & Graphite with subtle grid texture) */
.hero {{
    position: relative;
    background:
        radial-gradient(circle at 88% 20%, rgba(194, 94, 40, 0.22), transparent 42%),
        linear-gradient(125deg, #132A22 0%, #173B2E 58%, #1E4D3C 100%);
    border-radius: 18px;
    padding: 1.75rem 2rem;
    color: #FFFFFF;
    margin: 0.2rem 0 1.4rem;
    box-shadow: 0 12px 30px -10px rgba(19, 42, 34, 0.28);
    border: 1px solid rgba(255, 255, 255, 0.08);
    overflow: hidden;
}}
.hero .kicker {{
    display: inline-block;
    color: #F3C692;
    background: rgba(243, 198, 146, 0.12);
    border: 1px solid rgba(243, 198, 146, 0.26);
    padding: 0.22rem 0.65rem;
    border-radius: 999px;
    font-size: 0.68rem;
    font-weight: 700;
    letter-spacing: 0.12em;
    text-transform: uppercase;
}}
.hero h1 {{
    color: #FFFFFF;
    font-family: 'Plus Jakarta Sans', sans-serif;
    font-size: clamp(1.6rem, 2.8vw, 2.25rem);
    font-weight: 800;
    letter-spacing: -0.025em;
    margin: 0.55rem 0 0.35rem;
    line-height: 1.15;
}}
.hero p {{
    color: #D1DFD8;
    margin: 0;
    font-size: 0.93rem;
    max-width: 680px;
}}

/* Section Headings */
.section-wrap {{
    margin: 1rem 0 0.65rem;
    padding-left: 0.7rem;
    border-left: 3px solid {EMERALD};
}}
.section-title {{
    color: {CHARCOAL};
    font-family: 'Plus Jakarta Sans', sans-serif;
    font-size: 1.12rem;
    font-weight: 800;
    letter-spacing: -0.015em;
    margin: 0;
    line-height: 1.25;
}}
.section-sub {{
    color: {MUTED};
    font-size: 0.82rem;
    margin: 0.15rem 0 0;
}}

/* KPI Cards */
.kpi {{
    background: {SURFACE};
    border: 1px solid {BORDER};
    border-top: 3px solid {EMERALD};
    border-radius: 14px;
    padding: 1.1rem 1.2rem;
    min-height: 122px;
    box-shadow: 0 2px 8px rgba(24, 24, 27, 0.035);
    transition: transform 0.18s ease, box-shadow 0.18s ease;
}}
.kpi:hover {{
    transform: translateY(-2px);
    box-shadow: 0 10px 22px rgba(24, 24, 27, 0.065);
}}
.kpi-label {{
    color: {MUTED};
    font-size: 0.69rem;
    font-weight: 700;
    letter-spacing: 0.08em;
    text-transform: uppercase;
}}
.kpi-value {{
    color: {CHARCOAL};
    font-family: 'Plus Jakarta Sans', sans-serif;
    font-size: 1.9rem;
    font-weight: 800;
    letter-spacing: -0.02em;
    margin-top: 0.35rem;
    line-height: 1.15;
}}
.kpi-foot {{
    color: #71717A;
    font-size: 0.75rem;
    margin-top: 0.25rem;
}}

/* Callout Boxes */
.insight {{
    background: #EDF5F1;
    border: 1px solid #CDE3D8;
    border-left: 4px solid {EMERALD};
    color: #163B2C;
    padding: 0.95rem 1.15rem;
    border-radius: 11px;
    margin: 0.7rem 0 1.1rem;
    font-size: 0.86rem;
    line-height: 1.5;
}}
.insight b {{
    color: {EMERALD};
    font-family: 'Plus Jakarta Sans', sans-serif;
    font-size: 0.82rem;
    text-transform: uppercase;
    letter-spacing: 0.05em;
}}
.note {{
    background: #FDF6EE;
    border: 1px solid #F1DEC8;
    border-left: 4px solid {COPPER};
    color: #6B3A1D;
    padding: 0.85rem 1.05rem;
    border-radius: 11px;
    font-size: 0.82rem;
    margin: 0.65rem 0 1rem;
    line-height: 1.48;
}}

/* Charts, Tables & Expanders */
div[data-testid="stPlotlyChart"] {{
    background: {SURFACE};
    border: 1px solid {BORDER};
    border-radius: 14px;
    padding: 0.55rem 0.55rem 0.25rem;
    box-shadow: 0 2px 8px rgba(24, 24, 27, 0.03);
}}
div[data-testid="stDataFrame"] {{
    background: {SURFACE};
    border: 1px solid {BORDER};
    border-radius: 12px;
    overflow: hidden;
    box-shadow: 0 2px 6px rgba(24, 24, 27, 0.025);
}}
div[data-testid="stExpander"] {{
    background: {SURFACE};
    border: 1px solid {BORDER};
    border-radius: 12px;
}}

/* Buttons */
.stDownloadButton > button {{
    background-color: {EMERALD};
    color: #FFFFFF;
    border: none;
    border-radius: 9px;
    padding: 0.45rem 1rem;
    font-weight: 600;
    font-size: 0.84rem;
    transition: background-color 0.15s ease;
}}
.stDownloadButton > button:hover {{
    background-color: #0B3E26;
    color: #FFFFFF;
}}

/* Findings Card */
.finding-card {{
    background: {SURFACE};
    border: 1px solid {BORDER};
    border-radius: 14px;
    padding: 1.15rem 1.35rem;
    margin-bottom: 0.9rem;
    box-shadow: 0 2px 8px rgba(24, 24, 27, 0.03);
}}
.finding-card h4 {{
    font-family: 'Plus Jakarta Sans', sans-serif;
    color: {CHARCOAL};
    font-size: 1rem;
    font-weight: 700;
    margin: 0 0 0.45rem;
}}

/* Footer */
.footer {{
    border-top: 1px solid {BORDER};
    color: {MUTED};
    text-align: center;
    padding: 1.4rem 0 0.6rem;
    font-size: 0.76rem;
    margin-top: 2.2rem;
}}
#MainMenu, footer {{visibility: hidden;}}
</style>
""", unsafe_allow_html=True)


# --------------------------- Data layer (OOP) ---------------------------
class ResearchData:
    """Loads and prepares the workbook used by the research dashboard."""
    def __init__(self, path):
        self.path = path

    def load(self):
        data = {
            "sector": pd.read_excel(self.path, sheet_name="Sector_Annual"),
            "bank_type": pd.read_excel(self.path, sheet_name="Sector_Bank_Type"),
            "banks": pd.read_excel(self.path, sheet_name="Selected_Banks"),
            "sources": pd.read_excel(self.path, sheet_name="Source_Log")
        }
        for frame in data.values():
            if "Year" in frame.columns:
                frame["Year"] = pd.to_numeric(frame["Year"], errors="coerce")
        if "Bank_Name" in data["banks"]:
            data["banks"]["Bank_Name"] = data["banks"]["Bank_Name"].astype("string").str.strip()
        return data


@st.cache_data(show_spinner="Loading research workbook...")
def load_data(path):
    return ResearchData(path).load()


FILE = "Bangladesh_Loan_Default_Risk_Data_Collected.xlsx"
try:
    DATA = load_data(FILE)
    sector = DATA["sector"].copy()
    bank_type = DATA["bank_type"].copy()
    banks = DATA["banks"].copy()
    sources = DATA["sources"].copy()
except Exception as exc:
    st.error("Unable to load the Excel workbook.")
    st.exception(exc)
    st.info("Check the workbook filename, repository location and worksheet names.")
    st.stop()


# --------------------------- Helpers ---------------------------
def num(df, col):
    if col not in df.columns:
        return pd.Series(np.nan, index=df.index, dtype="float64")
    return pd.to_numeric(df[col], errors="coerce")


def pct(x):
    return f"{x:.2f}%" if pd.notna(x) else "N/A"


def kpi(label, value, foot, accent=EMERALD):
    st.markdown(f"""
    <div class="kpi" style="border-top-color:{accent}">
      <div class="kpi-label">{label}</div>
      <div class="kpi-value">{value}</div>
      <div class="kpi-foot">{foot}</div>
    </div>""", unsafe_allow_html=True)


def section(title, subtitle=""):
    sub_html = f'<div class="section-sub">{subtitle}</div>' if subtitle else ""
    st.markdown(
        f'<div class="section-wrap"><div class="section-title">{title}</div>{sub_html}</div>',
        unsafe_allow_html=True
    )


def insight(text):
    st.markdown(f'<div class="insight"><b>Research insight</b><br>{text}</div>', unsafe_allow_html=True)


def note(text):
    st.markdown(f'<div class="note">{text}</div>', unsafe_allow_html=True)


def polish(fig, height=390, hovermode="x unified"):
    fig.update_layout(
        template="plotly_white",
        height=height,
        font=dict(family="Inter, sans-serif", color=INK, size=12),
        title_font=dict(family="Plus Jakarta Sans, sans-serif", size=15, color=CHARCOAL),
        margin=dict(l=20, r=20, t=50, b=30),
        paper_bgcolor=SURFACE,
        plot_bgcolor=SURFACE,
        legend=dict(orientation="h", y=1.06, x=0, title_text=""),
        hovermode=hovermode,
        hoverlabel=dict(bgcolor=CHARCOAL, font_color="#FFFFFF", bordercolor=CHARCOAL)
    )
    fig.update_xaxes(showgrid=False, zeroline=False, linecolor=BORDER, tickfont=dict(color=MUTED))
    fig.update_yaxes(gridcolor="#EFEFE9", zeroline=False, tickfont=dict(color=MUTED))
    return fig


def csv_download(frame, label, filename):
    st.download_button(
        label,
        frame.to_csv(index=False).encode("utf-8-sig"),
        file_name=filename,
        mime="text/csv"
    )


# --------------------------- Sidebar ---------------------------
with st.sidebar:
    st.markdown("""
    <div class="sidebar-brand">
      <h3>🏦 BANGLADESH BANKING</h3>
      <p>Research · Analytics · Risk</p>
    </div>
    """, unsafe_allow_html=True)
    st.divider()
    page = st.radio("NAVIGATION", [
        "Executive Overview", "Banking Sector", "Selected Bank Analysis",
        "Financial Indicators", "Risk Relationships",
        "Data Quality & Sources", "Research Findings"
    ])
    st.divider()
    st.markdown("**ANALYSIS FILTERS**")
    bank_list = sorted(banks["Bank_Name"].dropna().unique().tolist())
    chosen_banks = st.multiselect("Selected banks", bank_list, default=bank_list)
    years = sorted(banks["Year"].dropna().astype(int).unique().tolist())
    if years:
        year_range = st.slider("Bank analysis period", min(years), max(years), (min(years), max(years)))
    else:
        year_range = (0, 9999)
    st.caption("Filters apply to selected-bank analysis.")
    st.divider()
    st.markdown("**Study coverage**")
    st.markdown("- Sector: 2015–2025\n- Selected banks: 2019–2024")

filtered = banks[
    banks["Bank_Name"].isin(chosen_banks) &
    banks["Year"].between(year_range[0], year_range[1])
].copy()

st.markdown("""
<div class="hero">
  <div class="kicker">Bangladesh Banking Research</div>
  <h1>Loan Default Risk Analysis</h1>
  <p>Banking-sector trends, comparative performance and financial risk indicators.</p>
</div>
""", unsafe_allow_html=True)


# =========================== 1. EXECUTIVE OVERVIEW ===========================
if page == "Executive Overview":
    section("Executive Overview", "A high-level view of sector credit risk and selected-bank financial indicators.")
    sector_valid = sector.dropna(subset=["Gross_NPL_Ratio_pct_Calculated"]).sort_values("Year")
    latest = sector_valid.iloc[-1] if not sector_valid.empty else None
    latest_npl = num(sector_valid, "Gross_NPL_Ratio_pct_Calculated").iloc[-1] if latest is not None else np.nan
    avg_npl = num(filtered, "Gross_NPL_Ratio_pct_Calculated").mean()
    avg_roa = num(filtered, "ROA_pct_Calculated").mean()
    avg_roe = num(filtered, "ROE_pct_Calculated").mean()

    cols = st.columns(4)
    with cols[0]: kpi("LATEST SECTOR NPL", pct(latest_npl), f"Year {int(latest['Year'])}" if latest is not None else "Unavailable", EMERALD)
    with cols[1]: kpi("SELECTED BANKS", str(filtered["Bank_Name"].nunique()), "Banks in current filter", TEAL)
    with cols[2]: kpi("AVERAGE BANK NPL", pct(avg_npl), "Selected bank-year observations", COPPER)
    with cols[3]: kpi("AVERAGE BANK ROA", pct(avg_roa), "Calculated ROA", OCHRE)

    st.write("")
    left, right = st.columns([1.45, 1])
    with left:
        section("Sector NPL trajectory", "Calculated sector ratio where total-loan data is available.")
        if not sector_valid.empty:
            fig = px.area(
                sector_valid, x="Year", y="Gross_NPL_Ratio_pct_Calculated",
                markers=True, labels={"Gross_NPL_Ratio_pct_Calculated": "NPL ratio (%)"}
            )
            fig.update_traces(
                line=dict(color=EMERALD, width=2.8),
                fillcolor="rgba(15, 81, 50, 0.11)",
                marker=dict(size=8, color=COPPER, line=dict(width=1.5, color="#FFFFFF"))
            )
            st.plotly_chart(polish(fig), use_container_width=True)
        else:
            st.warning("No calculated sector NPL observations.")
    with right:
        section("Average NPL by bank", "Current filter.")
        if not filtered.empty:
            avg = filtered.groupby("Bank_Name", as_index=False)["Gross_NPL_Ratio_pct_Calculated"].mean().sort_values("Gross_NPL_Ratio_pct_Calculated")
            fig = px.bar(
                avg, x="Gross_NPL_Ratio_pct_Calculated", y="Bank_Name", orientation="h",
                text="Gross_NPL_Ratio_pct_Calculated",
                color="Gross_NPL_Ratio_pct_Calculated",
                color_continuous_scale=["#D1EAE0", TEAL, EMERALD, "#0B3522"],
                labels={"Gross_NPL_Ratio_pct_Calculated": "NPL ratio (%)", "Bank_Name": ""}
            )
            fig.update_traces(texttemplate="%{text:.2f}%", textposition="outside")
            fig.update_layout(coloraxis_showscale=False)
            st.plotly_chart(polish(fig, hovermode="y unified"), use_container_width=True)
        else:
            st.info("Select at least one bank.")

    if len(sector_valid) > 1:
        first, last = sector_valid.iloc[0], sector_valid.iloc[-1]
        change = last["Gross_NPL_Ratio_pct_Calculated"] - first["Gross_NPL_Ratio_pct_Calculated"]
        insight(f"Available sector NPL observations changed by {change:.2f} percentage points between {int(first['Year'])} and {int(last['Year'])}. This is a descriptive trend, not a causal finding.")

    section("Selected-bank financial snapshot")
    if not filtered.empty:
        summary = filtered.groupby("Bank_Name").agg(
            Average_NPL=("Gross_NPL_Ratio_pct_Calculated", "mean"),
            Average_ROA=("ROA_pct_Calculated", "mean"),
            Average_ROE=("ROE_pct_Calculated", "mean"),
            Average_Provision_Coverage=("Provision_Coverage_pct_Calculated", "mean")
        ).round(2).reset_index()
        st.dataframe(summary, use_container_width=True, hide_index=True)
    else:
        st.info("No records match the current filters.")


# =========================== 2. SECTOR ===========================
elif page == "Banking Sector":
    section("Banking Sector Analysis", "Historical sector-level NPL ratios and reported bank-type comparison.")
    sector_valid = sector.dropna(subset=["Gross_NPL_Ratio_pct_Calculated"]).sort_values("Year")

    section("Historical sector NPL ratio", "Calculated ratio: gross NPL divided by total loans, multiplied by 100.")
    if not sector_valid.empty:
        fig = px.line(
            sector_valid, x="Year", y="Gross_NPL_Ratio_pct_Calculated",
            markers=True, text="Gross_NPL_Ratio_pct_Calculated",
            labels={"Gross_NPL_Ratio_pct_Calculated": "NPL ratio (%)"}
        )
        fig.update_traces(
            line=dict(color=EMERALD, width=3),
            marker=dict(size=9, color=COPPER, line=dict(width=1.5, color="#FFFFFF")),
            texttemplate="%{text:.2f}%",
            textposition="top center"
        )
        st.plotly_chart(polish(fig, 430), use_container_width=True)
        if len(sector_valid) > 1:
            a, b = sector_valid.iloc[0], sector_valid.iloc[-1]
            insight(f"The available calculated sector NPL ratio moved from {a['Gross_NPL_Ratio_pct_Calculated']:.2f}% in {int(a['Year'])} to {b['Gross_NPL_Ratio_pct_Calculated']:.2f}% in {int(b['Year'])}.")
    note("Sector-level calculated NPL ratios are not available for every year. Missing denominators are not treated as zero.")

    section("Reported NPL ratio by bank type")
    if "Gross_NPL_Ratio_pct_Reported" in bank_type.columns:
        type_avg = bank_type.groupby("Bank_Type_As_Reported", dropna=False)["Gross_NPL_Ratio_pct_Reported"].mean().reset_index()
        type_avg = type_avg.dropna(subset=["Gross_NPL_Ratio_pct_Reported"])
        if not type_avg.empty:
            fig = px.bar(
                type_avg, x="Bank_Type_As_Reported", y="Gross_NPL_Ratio_pct_Reported",
                color="Bank_Type_As_Reported", text="Gross_NPL_Ratio_pct_Reported",
                color_discrete_sequence=SERIES_COLORS,
                labels={"Gross_NPL_Ratio_pct_Reported": "Average reported NPL (%)", "Bank_Type_As_Reported": "Bank Type"}
            )
            fig.update_traces(texttemplate="%{text:.2f}%", textposition="outside")
            fig.update_layout(showlegend=False)
            st.plotly_chart(polish(fig, 380, hovermode="closest"), use_container_width=True)
    note("Bank-type total-loan data is unavailable. The chart therefore uses reported ratios, not recalculated ratios.")

    with st.expander("View sector annual data"):
        st.dataframe(sector, use_container_width=True, hide_index=True)
    with st.expander("View bank-type data"):
        st.dataframe(bank_type, use_container_width=True, hide_index=True)


# =========================== 3. BANK ANALYSIS ===========================
elif page == "Selected Bank Analysis":
    section("Selected Bank Analysis", "Compare the five selected private commercial banks over the chosen period.")
    if filtered.empty:
        st.warning("No observations match the current filters.")
    else:
        section("NPL ratio trend", "Calculated NPL ratio by bank and year.")
        fig = px.line(
            filtered.sort_values("Year"), x="Year", y="Gross_NPL_Ratio_pct_Calculated",
            color="Bank_Name", markers=True,
            color_discrete_sequence=SERIES_COLORS,
            labels={"Gross_NPL_Ratio_pct_Calculated": "NPL ratio (%)"}
        )
        fig.update_traces(line=dict(width=2.6), marker=dict(size=7))
        st.plotly_chart(polish(fig, 420), use_container_width=True)

        left, right = st.columns(2)
        with left:
            section("Average NPL comparison")
            avg = filtered.groupby("Bank_Name", as_index=False)["Gross_NPL_Ratio_pct_Calculated"].mean().sort_values("Gross_NPL_Ratio_pct_Calculated")
            fig = px.bar(
                avg, x="Gross_NPL_Ratio_pct_Calculated", y="Bank_Name", orientation="h",
                text="Gross_NPL_Ratio_pct_Calculated",
                color="Gross_NPL_Ratio_pct_Calculated",
                color_continuous_scale=["#D1EAE0", TEAL, EMERALD, "#0B3522"],
                labels={"Gross_NPL_Ratio_pct_Calculated": "NPL ratio (%)", "Bank_Name": ""}
            )
            fig.update_traces(texttemplate="%{text:.2f}%", textposition="outside")
            fig.update_layout(coloraxis_showscale=False)
            st.plotly_chart(polish(fig, 360, hovermode="y unified"), use_container_width=True)
        with right:
            section("NPL distribution")
            fig = px.box(
                filtered, x="Bank_Name", y="Gross_NPL_Ratio_pct_Calculated",
                color="Bank_Name", color_discrete_sequence=SERIES_COLORS,
                labels={"Gross_NPL_Ratio_pct_Calculated": "NPL ratio (%)", "Bank_Name": ""}
            )
            fig.update_layout(showlegend=False)
            st.plotly_chart(polish(fig, 360, hovermode="closest"), use_container_width=True)

        section("Comparative descriptive statistics")
        stats = filtered.groupby("Bank_Name").agg(
            Mean=("Gross_NPL_Ratio_pct_Calculated", "mean"),
            Median=("Gross_NPL_Ratio_pct_Calculated", "median"),
            Minimum=("Gross_NPL_Ratio_pct_Calculated", "min"),
            Maximum=("Gross_NPL_Ratio_pct_Calculated", "max"),
            Standard_Deviation=("Gross_NPL_Ratio_pct_Calculated", "std"),
            Observations=("Gross_NPL_Ratio_pct_Calculated", "count")
        ).round(2).reset_index()
        st.dataframe(stats, use_container_width=True, hide_index=True)
        csv_download(stats, "Download comparison table", "bank_comparison.csv")


# =========================== 4. FINANCIAL INDICATORS ===========================
elif page == "Financial Indicators":
    section("Financial Performance", "Compare profitability and provision coverage across selected banks.")
    if filtered.empty:
        st.warning("No observations match the current filters.")
    else:
        indicator_map = {
            "Return on Assets (ROA)": "ROA_pct_Calculated",
            "Return on Equity (ROE)": "ROE_pct_Calculated",
            "Provision Coverage": "Provision_Coverage_pct_Calculated"
        }
        choice = st.selectbox("Choose an indicator", list(indicator_map))
        col = indicator_map[choice]
        plot_data = filtered.copy()
        plot_data[col] = num(plot_data, col)
        plot_data = plot_data.dropna(subset=[col])
        if plot_data.empty:
            st.info("No non-missing values for this indicator in the selected period.")
        else:
            avg = plot_data.groupby("Bank_Name", as_index=False)[col].mean()
            left, right = st.columns([1, 1.35])
            with left:
                section(f"{choice}: bank comparison")
                fig = px.bar(
                    avg.sort_values(col), x=col, y="Bank_Name", orientation="h",
                    text=col, color=col,
                    color_continuous_scale=["#F5DEC9", COPPER, "#8A3B12"],
                    labels={col: f"{choice} (%)", "Bank_Name": ""}
                )
                fig.update_traces(texttemplate="%{text:.2f}%", textposition="outside")
                fig.update_layout(coloraxis_showscale=False)
                st.plotly_chart(polish(fig, 390, hovermode="y unified"), use_container_width=True)
            with right:
                section(f"{choice}: yearly trend")
                fig = px.line(
                    plot_data.sort_values("Year"), x="Year", y=col,
                    color="Bank_Name", markers=True,
                    color_discrete_sequence=SERIES_COLORS,
                    labels={col: f"{choice} (%)"}
                )
                fig.update_traces(line=dict(width=2.6), marker=dict(size=7))
                st.plotly_chart(polish(fig, 390), use_container_width=True)

            st.dataframe(avg.round(2), use_container_width=True, hide_index=True)
    note("ROA and ROE use calculated values for consistent comparison. Provision Coverage is a project-calculated indicator, not automatically a regulatory adequacy ratio.")


# =========================== 5. RISK RELATIONSHIPS ===========================
elif page == "Risk Relationships":
    section("Risk Relationship Analysis", "Explore relationships among NPL ratio, profitability and provision coverage.")
    if filtered.empty:
        st.warning("Select at least one bank and a valid year range.")
    else:
        cols = ["Gross_NPL_Ratio_pct_Calculated", "ROA_pct_Calculated", "ROE_pct_Calculated", "Provision_Coverage_pct_Calculated"]
        labels = {
            "Gross_NPL_Ratio_pct_Calculated": "NPL Ratio",
            "ROA_pct_Calculated": "ROA",
            "ROE_pct_Calculated": "ROE",
            "Provision_Coverage_pct_Calculated": "Provision Coverage"
        }
        corr = filtered[cols].apply(pd.to_numeric, errors="coerce").rename(columns=labels).corr()

        section("Dynamic correlation matrix", "Recalculated from the currently selected banks and years.")
        fig = px.imshow(
            corr, text_auto=".2f", zmin=-1, zmax=1,
            color_continuous_scale=["#B84A27", "#FAF9F6", "#0F5132"],
            aspect="auto"
        )
        st.plotly_chart(polish(fig, 420, hovermode="closest"), use_container_width=True)
        st.caption(f"Current selection: {len(filtered)} bank-year records. Pairwise correlations use available observations.")

        section("Explore two indicators")
        c1, c2 = st.columns(2)
        with c1:
            x = st.selectbox("X-axis indicator", list(labels.values()), index=0)
        with c2:
            y = st.selectbox("Y-axis indicator", list(labels.values()), index=1)

        plot_data = filtered[cols].apply(pd.to_numeric, errors="coerce").rename(columns=labels)
        plot_data["Bank_Name"] = filtered["Bank_Name"].values
        plot_data["Year"] = filtered["Year"].values
        plot_data = plot_data.dropna(subset=[x, y])
        if not plot_data.empty:
            fig = px.scatter(
                plot_data, x=x, y=y, color="Bank_Name",
                hover_data=["Year"], trendline="ols",
                color_discrete_sequence=SERIES_COLORS
            )
            fig.update_traces(marker=dict(size=10, opacity=0.88, line=dict(width=1, color="#FFFFFF")))
            st.plotly_chart(polish(fig, 420, hovermode="closest"), use_container_width=True)
            r = plot_data[x].corr(plot_data[y])
            if pd.notna(r):
                insight(f"Pearson correlation between {x} and {y} for the current selection is {r:.2f}. This indicates association, not causation.")
        else:
            st.info("Not enough paired observations for this selection.")
    note("Filtered dashboard correlations can differ from the full-sample correlations reported in the research notebook.")


# =========================== 6. DATA QUALITY & SOURCES ===========================
elif page == "Data Quality & Sources":
    section("Data Quality & Source Transparency", "Inspect dataset coverage, missing values, duplicates and source documentation.")
    frames = {"Sector Annual": sector, "Sector Bank Type": bank_type, "Selected Banks": banks, "Source Log": sources}
    total_cells = sum(df.size for df in frames.values())
    missing = sum(int(df.isna().sum().sum()) for df in frames.values())
    completeness = (100 * (total_cells - missing) / total_cells) if total_cells else np.nan

    c1, c2, c3 = st.columns(3)
    with c1: kpi("TOTAL RECORDS", f"{sum(len(df) for df in frames.values()):,}", "Across four worksheets", EMERALD)
    with c2: kpi("CELL COMPLETENESS", pct(completeness), "Non-missing cells / all cells", TEAL)
    with c3: kpi("MISSING CELLS", f"{missing:,}", "Not replaced with zero", COPPER)

    st.write("")
    section("Dataset structure")
    structure = pd.DataFrame([
        {"Dataset": name, "Rows": len(df), "Columns": len(df.columns), "Missing cells": int(df.isna().sum().sum())}
        for name, df in frames.items()
    ])
    st.dataframe(structure, use_container_width=True, hide_index=True)

    section("Missing values by column")
    choice = st.selectbox("Dataset to inspect", list(frames))
    chosen = frames[choice]
    report = chosen.isna().sum().rename("Missing_Count").reset_index().rename(columns={"index": "Column"})
    report["Missing_Percent"] = (report["Missing_Count"] / len(chosen) * 100).round(2) if len(chosen) else 0
    report = report[report["Missing_Count"] > 0].sort_values("Missing_Count", ascending=False)
    if report.empty:
        st.success("No missing values in this worksheet.")
    else:
        st.dataframe(report, use_container_width=True, hide_index=True)

    section("Duplicate record check")
    duplicates = pd.DataFrame([
        {"Dataset": name, "Full-row duplicates": int(df.duplicated().sum())}
        for name, df in frames.items()
    ])
    st.dataframe(duplicates, use_container_width=True, hide_index=True)

    section("Source log")
    st.dataframe(sources, use_container_width=True, hide_index=True)
    csv_download(sources, "Download source log", "research_source_log.csv")
    note("Cell completeness is a structural check only. It does not independently establish the reliability or accuracy of the underlying sources.")


# =========================== 7. RESEARCH FINDINGS ===========================
elif page == "Research Findings":
    section("Research Findings & Interpretation", "Current-filter findings are calculated from the loaded dataset.")
    sector_valid = sector.dropna(subset=["Gross_NPL_Ratio_pct_Calculated"]).sort_values("Year")

    c1, c2 = st.columns(2)
    with c1:
        st.markdown('<div class="finding-card"><h4>1. Banking sector trend</h4>', unsafe_allow_html=True)
        if len(sector_valid) > 1:
            a, b = sector_valid.iloc[0], sector_valid.iloc[-1]
            change = b["Gross_NPL_Ratio_pct_Calculated"] - a["Gross_NPL_Ratio_pct_Calculated"]
            st.write(f"Available calculated sector NPL ratio changed from **{a['Gross_NPL_Ratio_pct_Calculated']:.2f}%** in **{int(a['Year'])}** to **{b['Gross_NPL_Ratio_pct_Calculated']:.2f}%** in **{int(b['Year'])}**, a change of **{change:.2f} percentage points**.")
        else:
            st.info("Insufficient sector observations.")
        st.markdown('</div>', unsafe_allow_html=True)

        st.markdown('<div class="finding-card"><h4>3. NPL and profitability relationships</h4>', unsafe_allow_html=True)
        if not filtered.empty:
            p = filtered[["Gross_NPL_Ratio_pct_Calculated", "ROA_pct_Calculated", "ROE_pct_Calculated"]].apply(pd.to_numeric, errors="coerce")
            r1 = p["Gross_NPL_Ratio_pct_Calculated"].corr(p["ROA_pct_Calculated"])
            r2 = p["Gross_NPL_Ratio_pct_Calculated"].corr(p["ROE_pct_Calculated"])
            st.write(f"Current-filter Pearson correlations: NPL vs ROA = **{r1:.2f}**; NPL vs ROE = **{r2:.2f}**." if pd.notna(r1) and pd.notna(r2) else "Insufficient paired observations to calculate both correlations.")
        st.markdown('</div>', unsafe_allow_html=True)

    with c2:
        st.markdown('<div class="finding-card"><h4>2. Selected-bank comparison</h4>', unsafe_allow_html=True)
        if not filtered.empty:
            avg = filtered.groupby("Bank_Name")["Gross_NPL_Ratio_pct_Calculated"].mean().dropna().sort_values()
            if len(avg):
                st.write(f"In the current selection, **{avg.index[0]}** has the lowest average NPL ratio (**{avg.iloc[0]:.2f}%**) and **{avg.index[-1]}** the highest (**{avg.iloc[-1]:.2f}%**).")
            else:
                st.info("No NPL observations in current selection.")
        else:
            st.info("Select banks and years to generate findings.")
        st.markdown('</div>', unsafe_allow_html=True)

    st.markdown('<div class="finding-card"><h4>4. Interpretation and limitations</h4>', unsafe_allow_html=True)
    st.markdown("""
    - Correlation indicates association and does not prove causation.
    - The five selected private commercial banks do not represent all banks in Bangladesh.
    - Missing values remain missing and are not treated as zero.
    - Some regulatory NPL/provision values may use Solo basis while financial indicators may use Consolidated basis.
    - Reported and calculated ROA/ROE may differ because of reporting definitions or adjustments.
    - Classification and provisioning policy changes over time may affect comparability.
    - Sector-level calculated NPL ratios are unavailable for 2015–2019 due to missing total-loan data.
    """)
    st.markdown('</div>', unsafe_allow_html=True)


st.markdown("""
<div class="footer">
<b>Bangladesh Loan Default Risk Analysis</b><br>
Academic Research Dashboard · Python · Pandas · Plotly<br>
Descriptive and exploratory analysis based on the documented research dataset.
</div>
""", unsafe_allow_html=True)
