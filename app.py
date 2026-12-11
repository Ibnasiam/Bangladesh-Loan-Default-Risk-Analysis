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

# --------------------------- Editorial Charcoal & Burgundy Theme ---------------------------
CARBON   = "#111113"     # Primary dark / headings / active nav
INK      = "#27272A"     # Body text
MUTED    = "#71717A"     # Secondary / captions
ACCENT   = "#9F1239"     # Deep burgundy (primary highlight)
SLATE    = "#3F3F46"     # Secondary neutral dark
BRONZE   = "#B45309"     # Warm highlight
BG       = "#F5F5F7"     # Subtle cool-neutral canvas
SURFACE  = "#FFFFFF"     # Elevated white cards
BORDER   = "#E4E4E7"     # Clean 1px hairline border

SERIES_COLORS = [
    "#18181B",  # Carbon
    "#9F1239",  # Deep Burgundy
    "#52525B",  # Graphite
    "#B45309",  # Warm Bronze
    "#6D28D9",  # Muted Plum
    "#A1A1AA",  # Cool Silver
]

PLOT_CONFIG = {"displayModeBar": False, "responsive": True}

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

/* Tighten main page top/side spacing */
.block-container {{
    padding-top: 1.4rem !important;
    padding-bottom: 2rem !important;
    max-width: 1380px;
}}

/* Hide Streamlit header anchor links next to headings */
[data-testid="stHeaderActionElements"], a.header-anchor {{
    display: none !important;
}}

/* ---------------- Sidebar ---------------- */
[data-testid="stSidebar"] {{
    background-color: {SURFACE};
    border-right: 1px solid {BORDER};
}}
[data-testid="stSidebar"] > div:first-child {{
    padding-top: 1rem;
}}
.sidebar-brand {{
    padding: 0 0.1rem 0.65rem;
    border-bottom: 1px solid {BORDER};
    margin-bottom: 0.75rem;
}}
.sidebar-brand .brand-title {{
    font-family: 'Plus Jakarta Sans', sans-serif;
    font-weight: 800;
    font-size: 0.98rem;
    color: {CARBON};
    letter-spacing: -0.02em;
}}
.sidebar-brand .brand-sub {{
    font-size: 0.64rem;
    font-weight: 700;
    letter-spacing: 0.12em;
    color: {MUTED};
    text-transform: uppercase;
    margin-top: 0.2rem;
}}
.nav-label {{
    font-size: 0.65rem;
    font-weight: 700;
    letter-spacing: 0.1em;
    color: {MUTED};
    text-transform: uppercase;
    margin: 0.6rem 0 0.45rem 0.15rem;
}}

/* Full-width flat sidebar nav buttons */
[data-testid="stSidebar"] .stButton {{
    margin-bottom: 0.2rem;
}}
[data-testid="stSidebar"] .stButton > button {{
    width: 100%;
    justify-content: flex-start !important;
    text-align: left !important;
    border-radius: 8px !important;
    padding: 0.48rem 0.8rem !important;
    font-size: 0.84rem !important;
    font-weight: 500 !important;
    border: 1px solid transparent !important;
    box-shadow: none !important;
}}
[data-testid="stSidebar"] .stButton > button[kind="secondary"] {{
    background: transparent !important;
    color: {SLATE} !important;
}}
[data-testid="stSidebar"] .stButton > button[kind="secondary"]:hover {{
    background: #F4F4F5 !important;
    color: {CARBON} !important;
}}
[data-testid="stSidebar"] .stButton > button[kind="primary"] {{
    background: {CARBON} !important;
    color: #FFFFFF !important;
    font-weight: 600 !important;
}}

/* Clean sidebar multiselect tags (no default red) */
[data-testid="stSidebar"] span[data-baseweb="tag"] {{
    background-color: #27272A !important;
    color: #FFFFFF !important;
    border-radius: 6px !important;
    font-size: 0.74rem !important;
}}
[data-testid="stSidebar"] span[data-baseweb="tag"] svg {{
    fill: #D4D4D8 !important;
}}

/* Sidebar coverage box */
.coverage-box {{
    background: #FAFAFA;
    border: 1px solid {BORDER};
    border-radius: 9px;
    padding: 0.65rem 0.8rem;
    font-size: 0.75rem;
    color: {MUTED};
    line-height: 1.55;
    margin-top: 0.5rem;
}}
.coverage-box strong {{
    color: {CARBON};
}}

/* ---------------- Compact Executive Header ---------------- */
.hero {{
    background: {SURFACE};
    border: 1px solid {BORDER};
    border-radius: 12px;
    padding: 1.15rem 1.5rem;
    margin-bottom: 1.25rem;
    display: flex;
    flex-wrap: wrap;
    align-items: center;
    justify-content: space-between;
    gap: 1rem;
    box-shadow: 0 1px 2px rgba(17, 17, 19, 0.03);
}}
.hero-left .kicker {{
    display: inline-block;
    color: {ACCENT};
    background: #FFF1F2;
    border: 1px solid #FECDD3;
    padding: 0.14rem 0.55rem;
    border-radius: 5px;
    font-size: 0.65rem;
    font-weight: 700;
    letter-spacing: 0.1em;
    text-transform: uppercase;
}}
.hero-left h1 {{
    color: {CARBON};
    font-family: 'Plus Jakarta Sans', sans-serif;
    font-size: clamp(1.35rem, 2.2vw, 1.75rem);
    font-weight: 800;
    letter-spacing: -0.025em;
    margin: 0.35rem 0 0.15rem;
    line-height: 1.2;
}}
.hero-left p {{
    color: {MUTED};
    margin: 0;
    font-size: 0.86rem;
}}
.hero-meta {{
    display: flex;
    gap: 0.6rem;
    flex-wrap: wrap;
}}
.meta-chip {{
    background: #FAFAFA;
    border: 1px solid {BORDER};
    border-radius: 8px;
    padding: 0.45rem 0.75rem;
    min-width: 105px;
}}
.meta-chip .m-label {{
    font-size: 0.62rem;
    font-weight: 700;
    letter-spacing: 0.08em;
    text-transform: uppercase;
    color: {MUTED};
}}
.meta-chip .m-val {{
    font-family: 'Plus Jakarta Sans', sans-serif;
    font-size: 0.88rem;
    font-weight: 700;
    color: {CARBON};
    margin-top: 0.1rem;
}}

/* ---------------- Section Titles ---------------- */
.section-wrap {{
    margin: 0.9rem 0 0.55rem;
}}
.section-title {{
    color: {CARBON};
    font-family: 'Plus Jakarta Sans', sans-serif;
    font-size: 1.04rem;
    font-weight: 700;
    letter-spacing: -0.015em;
    margin: 0;
}}
.section-sub {{
    color: {MUTED};
    font-size: 0.8rem;
    margin: 0.12rem 0 0;
}}

/* ---------------- KPI Cards ---------------- */
.kpi {{
    background: {SURFACE};
    border: 1px solid {BORDER};
    border-radius: 11px;
    padding: 1rem 1.15rem;
    min-height: 108px;
    box-shadow: 0 1px 2px rgba(17, 17, 19, 0.03);
}}
.kpi-top {{
    display: flex;
    align-items: center;
    justify-content: space-between;
}}
.kpi-label {{
    color: {MUTED};
    font-size: 0.67rem;
    font-weight: 700;
    letter-spacing: 0.08em;
    text-transform: uppercase;
}}
.kpi-dot {{
    width: 8px;
    height: 8px;
    border-radius: 999px;
    display: inline-block;
}}
.kpi-value {{
    color: {CARBON};
    font-family: 'Plus Jakarta Sans', sans-serif;
    font-size: 1.8rem;
    font-weight: 800;
    letter-spacing: -0.025em;
    margin-top: 0.35rem;
    line-height: 1.15;
}}
.kpi-foot {{
    color: {MUTED};
    font-size: 0.74rem;
    margin-top: 0.2rem;
}}

/* ---------------- Callouts ---------------- */
.insight {{
    background: {SURFACE};
    border: 1px solid {BORDER};
    border-left: 3px solid {ACCENT};
    color: {INK};
    padding: 0.85rem 1.1rem;
    border-radius: 9px;
    margin: 0.65rem 0 1rem;
    font-size: 0.85rem;
    line-height: 1.5;
}}
.insight b {{
    color: {ACCENT};
    font-size: 0.73rem;
    text-transform: uppercase;
    letter-spacing: 0.07em;
}}
.note {{
    background: #FAFAFA;
    border: 1px solid {BORDER};
    border-left: 3px solid {SLATE};
    color: #52525B;
    padding: 0.8rem 1rem;
    border-radius: 9px;
    font-size: 0.81rem;
    margin: 0.6rem 0 0.95rem;
    line-height: 1.45;
}}

/* ---------------- Charts, Tables & Buttons ---------------- */
div[data-testid="stPlotlyChart"] {{
    background: {SURFACE};
    border: 1px solid {BORDER};
    border-radius: 11px;
    padding: 0.4rem 0.45rem 0.15rem;
    box-shadow: 0 1px 2px rgba(17, 17, 19, 0.025);
}}
div[data-testid="stDataFrame"] {{
    background: {SURFACE};
    border: 1px solid {BORDER};
    border-radius: 10px;
    overflow: hidden;
}}
div[data-testid="stExpander"] {{
    background: {SURFACE};
    border: 1px solid {BORDER};
    border-radius: 10px;
}}
.stDownloadButton > button {{
    background-color: {CARBON};
    color: #FFFFFF;
    border: none;
    border-radius: 8px;
    padding: 0.42rem 0.95rem;
    font-weight: 600;
    font-size: 0.82rem;
}}
.stDownloadButton > button:hover {{
    background-color: {ACCENT};
    color: #FFFFFF;
}}

.finding-card {{
    background: {SURFACE};
    border: 1px solid {BORDER};
    border-radius: 11px;
    padding: 1.05rem 1.25rem;
    margin-bottom: 0.85rem;
}}
.finding-card h4 {{
    font-family: 'Plus Jakarta Sans', sans-serif;
    color: {CARBON};
    font-size: 0.95rem;
    font-weight: 700;
    margin: 0 0 0.4rem;
}}

.footer {{
    border-top: 1px solid {BORDER};
    color: {MUTED};
    text-align: center;
    padding: 1.2rem 0 0.4rem;
    font-size: 0.74rem;
    margin-top: 2rem;
}}
#MainMenu, footer {{visibility: hidden;}}
</style>
""", unsafe_allow_html=True)


# --------------------------- Data Layer (Cached & Pre-cleaned for Speed) ---------------------------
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
        numeric_cols = [
            "Year",
            "Gross_NPL_Ratio_pct_Calculated",
            "Gross_NPL_Ratio_pct_Reported",
            "ROA_pct_Calculated",
            "ROE_pct_Calculated",
            "Provision_Coverage_pct_Calculated",
        ]
        for frame in data.values():
            for col in numeric_cols:
                if col in frame.columns:
                    frame[col] = pd.to_numeric(frame[col], errors="coerce")
        if "Bank_Name" in data["banks"]:
            data["banks"]["Bank_Name"] = data["banks"]["Bank_Name"].astype("string").str.strip()
        return data


@st.cache_data(show_spinner="Loading research workbook...")
def load_data(path):
    return ResearchData(path).load()


FILE = "Bangladesh_Loan_Default_Risk_Data_Collected.xlsx"
try:
    DATA = load_data(FILE)
    sector = DATA["sector"]
    bank_type = DATA["bank_type"]
    banks = DATA["banks"]
    sources = DATA["sources"]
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


def kpi(label, value, foot, accent=CARBON):
    st.markdown(f"""
    <div class="kpi">
      <div class="kpi-top">
        <span class="kpi-label">{label}</span>
        <span class="kpi-dot" style="background:{accent};"></span>
      </div>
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


def polish(fig, height=370, hovermode="x unified"):
    fig.update_layout(
        template="plotly_white",
        height=height,
        font=dict(family="Inter, sans-serif", color=INK, size=12),
        title_font=dict(family="Plus Jakarta Sans, sans-serif", size=14, color=CARBON),
        margin=dict(l=16, r=28, t=38, b=24),
        paper_bgcolor=SURFACE,
        plot_bgcolor=SURFACE,
        legend=dict(orientation="h", y=1.08, x=0, title_text=""),
        hovermode=hovermode,
        hoverlabel=dict(bgcolor=CARBON, font_color="#FFFFFF", bordercolor=CARBON)
    )
    fig.update_xaxes(showgrid=False, zeroline=False, linecolor=BORDER, tickfont=dict(color=MUTED))
    fig.update_yaxes(gridcolor="#F1F1F3", zeroline=False, tickfont=dict(color=MUTED))
    return fig


def csv_download(frame, label, filename):
    st.download_button(
        label,
        frame.to_csv(index=False).encode("utf-8-sig"),
        file_name=filename,
        mime="text/csv"
    )


# --------------------------- Navigation State & Sidebar ---------------------------
PAGES = [
    "Executive Overview",
    "Banking Sector",
    "Selected Bank Analysis",
    "Visual Analysis Lab",
    "Financial Indicators",
    "Risk Relationships",
    "Data Quality & Sources",
    "Research Findings",
]

if "page" not in st.session_state:
    st.session_state["page"] = PAGES[0]

with st.sidebar:
    st.markdown("""
    <div class="sidebar-brand">
      <div class="brand-title">🏦 BANGLADESH BANKING</div>
      <div class="brand-sub">Research · Analytics · Risk</div>
    </div>
    """, unsafe_allow_html=True)

    st.markdown('<div class="nav-label">Navigation</div>', unsafe_allow_html=True)
    for item in PAGES:
        btn_type = "primary" if st.session_state["page"] == item else "secondary"
        if st.button(item, key=f"nav_{item}", type=btn_type, use_container_width=True):
            st.session_state["page"] = item
            st.rerun()

    st.markdown('<div class="nav-label" style="margin-top:1.1rem;">Analysis Filters</div>', unsafe_allow_html=True)
    bank_list = sorted(banks["Bank_Name"].dropna().unique().tolist())
    chosen_banks = st.multiselect("Selected banks", bank_list, default=bank_list)
    years = sorted(banks["Year"].dropna().astype(int).unique().tolist())
    if years:
        year_range = st.slider("Bank analysis period", min(years), max(years), (min(years), max(years)))
    else:
        year_range = (0, 9999)
    st.caption("Filters apply to selected-bank analysis.")

    st.markdown("""
    <div class="coverage-box">
      <strong>Study coverage</strong><br>
      Sector: 2015–2025<br>
      Selected banks: 2019–2024
    </div>
    """, unsafe_allow_html=True)

page = st.session_state["page"]

filtered = banks[
    banks["Bank_Name"].isin(chosen_banks) &
    banks["Year"].between(year_range[0], year_range[1])
]

# --------------------------- Compact Executive Header ---------------------------
st.markdown(f"""
<div class="hero">
  <div class="hero-left">
    <div class="kicker">Bangladesh Banking Research</div>
    <h1>Loan Default Risk Analysis</h1>
    <p>Banking-sector trends, comparative performance and financial risk indicators.</p>
  </div>
  <div class="hero-meta">
    <div class="meta-chip">
      <div class="m-label">Active View</div>
      <div class="m-val">{page}</div>
    </div>
    <div class="meta-chip">
      <div class="m-label">Banks</div>
      <div class="m-val">{len(chosen_banks)} / {len(bank_list)}</div>
    </div>
    <div class="meta-chip">
      <div class="m-label">Period</div>
      <div class="m-val">{year_range[0]}–{year_range[1]}</div>
    </div>
  </div>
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
    with cols[0]: kpi("LATEST SECTOR NPL", pct(latest_npl), f"Year {int(latest['Year'])}" if latest is not None else "Unavailable", ACCENT)
    with cols[1]: kpi("SELECTED BANKS", str(filtered["Bank_Name"].nunique()), "Banks in current filter", CARBON)
    with cols[2]: kpi("AVERAGE BANK NPL", pct(avg_npl), "Selected bank-year observations", BRONZE)
    with cols[3]: kpi("AVERAGE BANK ROA", pct(avg_roa), "Calculated ROA", SLATE)

    st.write("")
    left, right = st.columns([1.4, 1])
    with left:
        section("Sector NPL trajectory", "Calculated sector ratio where total-loan data is available.")
        if not sector_valid.empty:
            fig = px.area(
                sector_valid, x="Year", y="Gross_NPL_Ratio_pct_Calculated",
                markers=True, labels={"Gross_NPL_Ratio_pct_Calculated": "NPL ratio (%)"}
            )
            fig.update_traces(
                line=dict(color=CARBON, width=2.6),
                fillcolor="rgba(24, 24, 27, 0.07)",
                marker=dict(size=7, color=ACCENT, line=dict(width=1.5, color="#FFFFFF"))
            )
            st.plotly_chart(polish(fig), use_container_width=True, config=PLOT_CONFIG)
        else:
            st.warning("No calculated sector NPL observations.")
    with right:
        section("Average NPL by bank", "Current filter.")
        if not filtered.empty:
            avg = filtered.groupby("Bank_Name", as_index=False)["Gross_NPL_Ratio_pct_Calculated"].mean().sort_values("Gross_NPL_Ratio_pct_Calculated")
            max_val = avg["Gross_NPL_Ratio_pct_Calculated"].max()
            fig = px.bar(
                avg, x="Gross_NPL_Ratio_pct_Calculated", y="Bank_Name", orientation="h",
                text="Gross_NPL_Ratio_pct_Calculated",
                color="Gross_NPL_Ratio_pct_Calculated",
                color_continuous_scale=["#D4D4D8", "#71717A", "#27272A", ACCENT],
                labels={"Gross_NPL_Ratio_pct_Calculated": "NPL ratio (%)", "Bank_Name": ""}
            )
            fig.update_traces(texttemplate="%{text:.2f}%", textposition="outside", cliponaxis=False)
            fig.update_layout(coloraxis_showscale=False)
            if pd.notna(max_val) and max_val > 0:
                fig.update_xaxes(range=[0, max_val * 1.22])
            st.plotly_chart(polish(fig, hovermode="y unified"), use_container_width=True, config=PLOT_CONFIG)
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
            line=dict(color=CARBON, width=2.8),
            marker=dict(size=8, color=ACCENT, line=dict(width=1.5, color="#FFFFFF")),
            texttemplate="%{text:.2f}%",
            textposition="top center",
            cliponaxis=False
        )
        st.plotly_chart(polish(fig, 410), use_container_width=True, config=PLOT_CONFIG)
        if len(sector_valid) > 1:
            a, b = sector_valid.iloc[0], sector_valid.iloc[-1]
            insight(f"The available calculated sector NPL ratio moved from {a['Gross_NPL_Ratio_pct_Calculated']:.2f}% in {int(a['Year'])} to {b['Gross_NPL_Ratio_pct_Calculated']:.2f}% in {int(b['Year'])}.")
    note("Sector-level calculated NPL ratios are not available for every year. Missing denominators are not treated as zero.")

    section("Reported NPL ratio by bank type")
    if "Gross_NPL_Ratio_pct_Reported" in bank_type.columns:
        type_avg = bank_type.groupby("Bank_Type_As_Reported", dropna=False)["Gross_NPL_Ratio_pct_Reported"].mean().reset_index()
        type_avg = type_avg.dropna(subset=["Gross_NPL_Ratio_pct_Reported"])
        if not type_avg.empty:
            max_val = type_avg["Gross_NPL_Ratio_pct_Reported"].max()
            fig = px.bar(
                type_avg, x="Bank_Type_As_Reported", y="Gross_NPL_Ratio_pct_Reported",
                color="Bank_Type_As_Reported", text="Gross_NPL_Ratio_pct_Reported",
                color_discrete_sequence=SERIES_COLORS,
                labels={"Gross_NPL_Ratio_pct_Reported": "Average reported NPL (%)", "Bank_Type_As_Reported": "Bank Type"}
            )
            fig.update_traces(texttemplate="%{text:.2f}%", textposition="outside", cliponaxis=False)
            fig.update_layout(showlegend=False)
            if pd.notna(max_val) and max_val > 0:
                fig.update_yaxes(range=[0, max_val * 1.18])
            st.plotly_chart(polish(fig, 370, hovermode="closest"), use_container_width=True, config=PLOT_CONFIG)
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
        fig.update_traces(line=dict(width=2.5), marker=dict(size=7))
        st.plotly_chart(polish(fig, 400), use_container_width=True, config=PLOT_CONFIG)

        left, right = st.columns(2)
        with left:
            section("Average NPL comparison")
            avg = filtered.groupby("Bank_Name", as_index=False)["Gross_NPL_Ratio_pct_Calculated"].mean().sort_values("Gross_NPL_Ratio_pct_Calculated")
            max_val = avg["Gross_NPL_Ratio_pct_Calculated"].max()
            fig = px.bar(
                avg, x="Gross_NPL_Ratio_pct_Calculated", y="Bank_Name", orientation="h",
                text="Gross_NPL_Ratio_pct_Calculated",
                color="Gross_NPL_Ratio_pct_Calculated",
                color_continuous_scale=["#D4D4D8", "#71717A", "#27272A", ACCENT],
                labels={"Gross_NPL_Ratio_pct_Calculated": "NPL ratio (%)", "Bank_Name": ""}
            )
            fig.update_traces(texttemplate="%{text:.2f}%", textposition="outside", cliponaxis=False)
            fig.update_layout(coloraxis_showscale=False)
            if pd.notna(max_val) and max_val > 0:
                fig.update_xaxes(range=[0, max_val * 1.22])
            st.plotly_chart(polish(fig, 350, hovermode="y unified"), use_container_width=True, config=PLOT_CONFIG)
        with right:
            section("NPL distribution")
            fig = px.box(
                filtered, x="Bank_Name", y="Gross_NPL_Ratio_pct_Calculated",
                color="Bank_Name", color_discrete_sequence=SERIES_COLORS,
                labels={"Gross_NPL_Ratio_pct_Calculated": "NPL ratio (%)", "Bank_Name": ""}
            )
            fig.update_layout(showlegend=False)
            st.plotly_chart(polish(fig, 350, hovermode="closest"), use_container_width=True, config=PLOT_CONFIG)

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



# =========================== 4. VISUAL ANALYSIS LAB ===========================
elif page == "Visual Analysis Lab":
    section(
        "Visual Analysis Lab",
        "Additional chart types selected to answer specific research questions."
    )

    if filtered.empty:
        st.warning("No observations match the current bank and year filters.")
    else:
        # 1. Donut chart: composition of gross NPL amount in the latest common year.
        section(
            "Gross NPL amount composition",
            "Share of the selected banks' combined gross NPL amount in the latest available year."
        )
        donut_data = filtered.copy()
        donut_data["Gross_NPL_BDT_mn"] = num(donut_data, "Gross_NPL_BDT_mn")
        donut_data = donut_data.dropna(subset=["Year", "Gross_NPL_BDT_mn"])
        donut_data = donut_data[donut_data["Gross_NPL_BDT_mn"] > 0]

        if not donut_data.empty:
            latest_common_year = int(donut_data["Year"].max())
            latest_npl = (
                donut_data[donut_data["Year"] == latest_common_year]
                .groupby("Bank_Name", as_index=False)["Gross_NPL_BDT_mn"]
                .sum()
            )
            if latest_npl["Gross_NPL_BDT_mn"].sum() > 0:
                fig = px.pie(
                    latest_npl,
                    names="Bank_Name",
                    values="Gross_NPL_BDT_mn",
                    hole=0.62,
                    color="Bank_Name",
                    color_discrete_sequence=SERIES_COLORS,
                    hover_data={"Gross_NPL_BDT_mn": ":,.2f"},
                )
                fig.update_traces(
                    textposition="inside",
                    textinfo="percent",
                    marker=dict(line=dict(color="#FFFFFF", width=2)),
                    hovertemplate="<b>%{label}</b><br>Gross NPL: ৳%{value:,.2f} mn<br>Share: %{percent}<extra></extra>"
                )
                fig.add_annotation(
                    text=f"<b>{latest_common_year}</b><br><span style='font-size:11px'>Financial year</span>",
                    x=0.5, y=0.5, showarrow=False,
                    font=dict(size=16, color=CARBON)
                )
                st.plotly_chart(
                    polish(fig, 420, hovermode="closest"),
                    use_container_width=True,
                    config=PLOT_CONFIG
                )
                st.caption(
                    "This chart compares absolute gross NPL amounts. A larger share may reflect a larger loan book, "
                    "so it should not be interpreted as the highest NPL risk ratio."
                )
            else:
                st.info("Gross NPL amounts sum to zero for the latest available year.")
        else:
            st.info("Gross NPL amount data is unavailable for the current selection.")

        st.divider()

        # 2. Histogram: distribution of observed bank-year NPL ratios.
        section(
            "Distribution of NPL ratios",
            "Shows how the selected bank-year NPL observations are distributed."
        )
        hist_data = filtered.copy()
        hist_data["Gross_NPL_Ratio_pct_Calculated"] = num(
            hist_data, "Gross_NPL_Ratio_pct_Calculated"
        )
        hist_data = hist_data.dropna(subset=["Gross_NPL_Ratio_pct_Calculated"])

        if not hist_data.empty:
            fig = px.histogram(
                hist_data,
                x="Gross_NPL_Ratio_pct_Calculated",
                color_discrete_sequence=[ACCENT],
                nbins=10,
                marginal="box",
                labels={"Gross_NPL_Ratio_pct_Calculated": "Calculated NPL ratio (%)"},
                hover_data=["Bank_Name", "Year"]
            )
            fig.update_traces(
                marker_line_color="#FFFFFF",
                marker_line_width=1,
                opacity=0.86
            )
            st.plotly_chart(
                polish(fig, 410, hovermode="closest"),
                use_container_width=True,
                config=PLOT_CONFIG
            )
            st.caption(
                f"Observations included: {len(hist_data)} bank-year records. "
                "The histogram describes the distribution, not a forecast."
            )
        else:
            st.info("No calculated NPL ratio observations for the selected filters.")

        st.divider()

        # 3. Radar chart: normalized indicator profile, not an overall score.
        section(
            "Financial indicator profile by bank",
            "A normalized profile of NPL, ROA, ROE and provision coverage."
        )
        radar_cols = [
            "Gross_NPL_Ratio_pct_Calculated",
            "ROA_pct_Calculated",
            "ROE_pct_Calculated",
            "Provision_Coverage_pct_Calculated"
        ]
        radar_labels = {
            "Gross_NPL_Ratio_pct_Calculated": "NPL (lower is better)",
            "ROA_pct_Calculated": "ROA",
            "ROE_pct_Calculated": "ROE",
            "Provision_Coverage_pct_Calculated": "Provision Coverage"
        }

        radar_base = filtered[["Bank_Name"] + radar_cols].copy()
        for col in radar_cols:
            radar_base[col] = num(radar_base, col)
        radar_avg = radar_base.groupby("Bank_Name")[radar_cols].mean()

        if len(radar_avg) >= 2:
            radar_scaled = radar_avg.copy()
            for col in radar_cols:
                low = radar_avg[col].min()
                high = radar_avg[col].max()
                if pd.isna(low) or pd.isna(high):
                    radar_scaled[col] = np.nan
                elif high == low:
                    radar_scaled[col] = 50.0
                else:
                    radar_scaled[col] = (radar_avg[col] - low) / (high - low) * 100

            # Reverse NPL so that a higher plotted value means a relatively lower NPL ratio.
            radar_scaled[radar_cols[0]] = 100 - radar_scaled[radar_cols[0]]
            radar_scaled = radar_scaled.rename(columns=radar_labels)

            radar_fig = go.Figure()
            for bank_name, row in radar_scaled.iterrows():
                values = row.tolist()
                values_closed = values + [values[0]]
                categories = list(radar_scaled.columns)
                categories_closed = categories + [categories[0]]
                radar_fig.add_trace(go.Scatterpolar(
                    r=values_closed,
                    theta=categories_closed,
                    name=bank_name,
                    fill="toself",
                    opacity=0.20,
                    line=dict(width=2)
                ))

            radar_fig.update_layout(
                polar=dict(
                    radialaxis=dict(
                        visible=True,
                        range=[0, 100],
                        tickvals=[0, 25, 50, 75, 100],
                        gridcolor="#E4E4E7"
                    ),
                    angularaxis=dict(gridcolor="#E4E4E7")
                )
            )
            st.plotly_chart(
                polish(radar_fig, 500, hovermode="closest"),
                use_container_width=True,
                config=PLOT_CONFIG
            )
            st.caption(
                "Values are min-max normalized within the currently selected banks. "
                "NPL is reversed so a higher value indicates a relatively lower NPL ratio. "
                "This is a visual comparison only, not a composite performance score."
            )
        else:
            st.info("Select at least two banks to compare their indicator profiles.")

        st.divider()

        # 4. Waterfall chart: annual percentage-point movement in sector NPL ratio.
        section(
            "Year-over-year movement in sector NPL ratio",
            "Shows the annual percentage-point increase or decrease in the available calculated sector ratio."
        )
        waterfall_data = sector.dropna(
            subset=["Year", "Gross_NPL_Ratio_pct_Calculated"]
        ).sort_values("Year").copy()
        waterfall_data["Gross_NPL_Ratio_pct_Calculated"] = num(
            waterfall_data, "Gross_NPL_Ratio_pct_Calculated"
        )
        waterfall_data = waterfall_data.dropna(
            subset=["Gross_NPL_Ratio_pct_Calculated"]
        )

        if len(waterfall_data) >= 2:
            years_w = waterfall_data["Year"].astype(int).astype(str).tolist()
            ratios_w = waterfall_data["Gross_NPL_Ratio_pct_Calculated"].tolist()
            changes_w = [ratios_w[0]] + [
                ratios_w[i] - ratios_w[i - 1] for i in range(1, len(ratios_w))
            ]
            measures = ["absolute"] + ["relative"] * (len(changes_w) - 1)
            labels_w = [f"{changes_w[0]:.2f} pp"] + [
                f"{v:+.2f} pp" for v in changes_w[1:]
            ]

            waterfall_fig = go.Figure(go.Waterfall(
                name="NPL movement",
                x=years_w,
                y=changes_w,
                measure=measures,
                text=labels_w,
                textposition="outside",
                connector={"line": {"color": "#A1A1AA", "width": 1}},
                increasing={"marker": {"color": ACCENT}},
                decreasing={"marker": {"color": "#0F766E"}},
                totals={"marker": {"color": CARBON}}
            ))
            waterfall_fig.update_layout(
                yaxis_title="NPL ratio movement (percentage points)",
                showlegend=False
            )
            st.plotly_chart(
                polish(waterfall_fig, 420, hovermode="x"),
                use_container_width=True,
                config=PLOT_CONFIG
            )
            st.caption(
                "The first bar is the first available NPL ratio level. Later bars show changes "
                "from the previous available observation, which may skip calendar years where data is missing."
            )
        else:
            st.info("At least two available sector NPL observations are needed for a waterfall chart.")

        note(
            "Chart selection is based on the available dataset. Donut charts show amount composition, "
            "histograms show distributions, radar charts show normalized profiles, and waterfall charts "
            "show period-to-period movement. These visuals do not establish causation."
        )


# =========================== 5. FINANCIAL INDICATORS ===========================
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
        plot_data = filtered.dropna(subset=[col])
        if plot_data.empty:
            st.info("No non-missing values for this indicator in the selected period.")
        else:
            avg = plot_data.groupby("Bank_Name", as_index=False)[col].mean()
            left, right = st.columns([1, 1.35])
            with left:
                section(f"{choice}: bank comparison")
                avg_sorted = avg.sort_values(col)
                max_val = avg_sorted[col].max()
                fig = px.bar(
                    avg_sorted, x=col, y="Bank_Name", orientation="h",
                    text=col, color=col,
                    color_continuous_scale=["#D4D4D8", "#71717A", CARBON],
                    labels={col: f"{choice} (%)", "Bank_Name": ""}
                )
                fig.update_traces(texttemplate="%{text:.2f}%", textposition="outside", cliponaxis=False)
                fig.update_layout(coloraxis_showscale=False)
                if pd.notna(max_val) and max_val > 0:
                    fig.update_xaxes(range=[0, max_val * 1.22])
                st.plotly_chart(polish(fig, 375, hovermode="y unified"), use_container_width=True, config=PLOT_CONFIG)
            with right:
                section(f"{choice}: yearly trend")
                fig = px.line(
                    plot_data.sort_values("Year"), x="Year", y=col,
                    color="Bank_Name", markers=True,
                    color_discrete_sequence=SERIES_COLORS,
                    labels={col: f"{choice} (%)"}
                )
                fig.update_traces(line=dict(width=2.5), marker=dict(size=7))
                st.plotly_chart(polish(fig, 375), use_container_width=True, config=PLOT_CONFIG)

            st.dataframe(avg.round(2), use_container_width=True, hide_index=True)
    note("ROA and ROE use calculated values for consistent comparison. Provision Coverage is a project-calculated indicator, not automatically a regulatory adequacy ratio.")


# =========================== 6. RISK RELATIONSHIPS ===========================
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
        corr = filtered[cols].rename(columns=labels).corr()

        section("Dynamic correlation matrix", "Recalculated from the currently selected banks and years.")
        fig = px.imshow(
            corr, text_auto=".2f", zmin=-1, zmax=1,
            color_continuous_scale=[ACCENT, "#FAFAFA", CARBON],
            aspect="auto"
        )
        st.plotly_chart(polish(fig, 400, hovermode="closest"), use_container_width=True, config=PLOT_CONFIG)
        st.caption(f"Current selection: {len(filtered)} bank-year records. Pairwise correlations use available observations.")

        section("Explore two indicators")
        c1, c2 = st.columns(2)
        with c1:
            x = st.selectbox("X-axis indicator", list(labels.values()), index=0)
        with c2:
            y = st.selectbox("Y-axis indicator", list(labels.values()), index=1)

        plot_data = filtered[cols].rename(columns=labels).copy()
        plot_data["Bank_Name"] = filtered["Bank_Name"].values
        plot_data["Year"] = filtered["Year"].values
        plot_data = plot_data.dropna(subset=[x, y])
        if not plot_data.empty:
            fig = px.scatter(
                plot_data, x=x, y=y, color="Bank_Name",
                hover_data=["Year"], trendline="ols",
                color_discrete_sequence=SERIES_COLORS
            )
            fig.update_traces(marker=dict(size=9, opacity=0.88, line=dict(width=1, color="#FFFFFF")))
            st.plotly_chart(polish(fig, 400, hovermode="closest"), use_container_width=True, config=PLOT_CONFIG)
            r = plot_data[x].corr(plot_data[y])
            if pd.notna(r):
                insight(f"Pearson correlation between {x} and {y} for the current selection is {r:.2f}. This indicates association, not causation.")
        else:
            st.info("Not enough paired observations for this selection.")
    note("Filtered dashboard correlations can differ from the full-sample correlations reported in the research notebook.")


# =========================== 7. DATA QUALITY & SOURCES ===========================
elif page == "Data Quality & Sources":
    section("Data Quality & Source Transparency", "Inspect dataset coverage, missing values, duplicates and source documentation.")
    frames = {"Sector Annual": sector, "Sector Bank Type": bank_type, "Selected Banks": banks, "Source Log": sources}
    total_cells = sum(df.size for df in frames.values())
    missing = sum(int(df.isna().sum().sum()) for df in frames.values())
    completeness = (100 * (total_cells - missing) / total_cells) if total_cells else np.nan

    c1, c2, c3 = st.columns(3)
    with c1: kpi("TOTAL RECORDS", f"{sum(len(df) for df in frames.values()):,}", "Across four worksheets", CARBON)
    with c2: kpi("CELL COMPLETENESS", pct(completeness), "Non-missing cells / all cells", SLATE)
    with c3: kpi("MISSING CELLS", f"{missing:,}", "Not replaced with zero", ACCENT)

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


# =========================== 8. RESEARCH FINDINGS ===========================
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
            p = filtered[["Gross_NPL_Ratio_pct_Calculated", "ROA_pct_Calculated", "ROE_pct_Calculated"]]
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
