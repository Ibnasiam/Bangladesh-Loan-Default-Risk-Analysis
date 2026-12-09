import streamlit as st
import pandas as pd
import numpy as np
import plotly.express as px
import plotly.graph_objects as go

st.set_page_config(
    page_title="Bangladesh Banking Risk | Research Dashboard",
    page_icon="🏦",
    layout="wide",
    initial_sidebar_state="expanded",
)

# --------------------------- Institutional Color Palette ---------------------------
SLATE_900 = "#0F172A"   # Primary dark / sidebar / headings
SLATE_800 = "#1E293B"   # Secondary dark
SLATE_600 = "#475569"   # Body text
SLATE_400 = "#94A3B8"   # Muted labels
BG_CANVAS = "#F8FAFC"   # Clean off-white background
SURFACE   = "#FFFFFF"   # Card background
BORDER    = "#E2E8F0"   # Subtle hairline border

PRIMARY   = "#1D4ED8"   # Institutional royal blue
TEAL      = "#0D9488"   # Secondary analytical accent
EMERALD   = "#059669"   # Positive / healthy indicator
AMBER     = "#D97706"   # Caution / moderate risk
CRIMSON   = "#DC2626"   # High risk / threshold alert

CHART_PALETTE = [
    "#1D4ED8",  # Royal Blue
    "#0D9488",  # Teal
    "#D97706",  # Amber
    "#6366F1",  # Indigo
    "#E11D48",  # Rose
    "#475569",  # Slate
]

# --------------------------- Custom CSS ---------------------------
st.markdown(f"""
<style>
@import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700&family=Plus+Jakarta+Sans:wght@600;700;800&display=swap');

html, body, [class*="css"] {{
    font-family: 'Inter', -apple-system, BlinkMacSystemFont, sans-serif;
    font-variant-numeric: tabular-nums;
}}
.stApp {{
    background-color: {BG_CANVAS};
    color: {SLATE_800};
}}

/* Sidebar */
[data-testid="stSidebar"] {{
    background: linear-gradient(180deg, {SLATE_900} 0%, #162033 100%);
    border-right: 1px solid rgba(255,255,255,0.06);
}}
[data-testid="stSidebar"] * {{
    color: #F1F5F9 !important;
}}
[data-testid="stSidebar"] .stCaption, [data-testid="stSidebar"] small {{
    color: #94A3B8 !important;
}}
[data-testid="stSidebar"] hr {{
    border-color: rgba(255,255,255,0.1) !important;
}}

/* Hero Banner */
.hero {{
    background: linear-gradient(120deg, {SLATE_900} 0%, #1E3A8A 65%, #0F766E 100%);
    border-radius: 16px;
    padding: 1.5rem 1.8rem;
    color: white;
    margin: 0.2rem 0 1.4rem;
    box-shadow: 0 10px 25px -5px rgba(15, 23, 42, 0.15);
}}
.hero-kicker {{
    color: #93C5FD;
    font-size: 0.72rem;
    font-weight: 700;
    letter-spacing: 0.12em;
    text-transform: uppercase;
}}
.hero h1 {{
    color: #FFFFFF;
    font-family: 'Plus Jakarta Sans', sans-serif;
    font-size: clamp(1.5rem, 2.6vw, 2.15rem);
    font-weight: 800;
    margin: 0.35rem 0 0.4rem;
    letter-spacing: -0.02em;
}}
.hero p {{
    color: #CBD5E1;
    margin: 0;
    font-size: 0.92rem;
}}
.pill-row {{
    display: flex;
    flex-wrap: wrap;
    gap: 0.5rem;
    margin-top: 0.9rem;
}}
.pill {{
    background: rgba(255, 255, 255, 0.12);
    border: 1px solid rgba(255, 255, 255, 0.18);
    color: #F8FAFC;
    padding: 0.25rem 0.7rem;
    border-radius: 999px;
    font-size: 0.75rem;
    font-weight: 500;
}}

/* Section Headers */
.section-title {{
    color: {SLATE_900};
    font-family: 'Plus Jakarta Sans', sans-serif;
    font-size: 1.15rem;
    font-weight: 700;
    margin: 0.75rem 0 0.15rem;
    letter-spacing: -0.01em;
}}
.section-sub {{
    color: {SLATE_600};
    font-size: 0.84rem;
    margin-bottom: 0.85rem;
}}

/* KPI Cards */
.kpi-card {{
    background: {SURFACE};
    border: 1px solid {BORDER};
    border-top: 3px solid {PRIMARY};
    border-radius: 12px;
    padding: 1.05rem 1.15rem;
    min-height: 122px;
    box-shadow: 0 1px 3px rgba(15, 23, 42, 0.05);
    transition: transform 0.15s ease, box-shadow 0.15s ease;
}}
.kpi-card:hover {{
    transform: translateY(-2px);
    box-shadow: 0 8px 18px rgba(15, 23, 42, 0.07);
}}
.kpi-label {{
    color: {SLATE_600};
    font-size: 0.72rem;
    font-weight: 700;
    letter-spacing: 0.06em;
    text-transform: uppercase;
}}
.kpi-value {{
    color: {SLATE_900};
    font-family: 'Plus Jakarta Sans', sans-serif;
    font-size: 1.85rem;
    font-weight: 800;
    margin: 0.25rem 0 0.2rem;
    line-height: 1.15;
}}
.kpi-foot {{
    color: {SLATE_400};
    font-size: 0.76rem;
    display: flex;
    align-items: center;
    gap: 0.4rem;
}}
.badge-up {{
    background: #FEE2E2;
    color: {CRIMSON};
    padding: 0.1rem 0.45rem;
    border-radius: 6px;
    font-weight: 600;
    font-size: 0.72rem;
}}
.badge-down {{
    background: #D1FAE5;
    color: {EMERALD};
    padding: 0.1rem 0.45rem;
    border-radius: 6px;
    font-weight: 600;
    font-size: 0.72rem;
}}

/* Callouts */
.insight-box {{
    background: #EFF6FF;
    border: 1px solid #BFDBFE;
    border-left: 4px solid {PRIMARY};
    color: #1E3A8A;
    padding: 0.9rem 1.1rem;
    border-radius: 10px;
    margin: 0.6rem 0 1rem;
    font-size: 0.87rem;
    line-height: 1.5;
}}
.note-box {{
    background: #FFFBEB;
    border: 1px solid #FDE68A;
    border-left: 4px solid {AMBER};
    color: #78350F;
    padding: 0.85rem 1rem;
    border-radius: 10px;
    font-size: 0.83rem;
    margin: 0.6rem 0 1rem;
    line-height: 1.45;
}}

/* Containers & Charts */
div[data-testid="stPlotlyChart"] {{
    background: {SURFACE};
    border: 1px solid {BORDER};
    border-radius: 12px;
    padding: 0.45rem;
    box-shadow: 0 1px 2px rgba(15, 23, 42, 0.03);
}}
div[data-testid="stDataFrame"] {{
    border: 1px solid {BORDER};
    border-radius: 10px;
    overflow: hidden;
}}

/* Tabs */
button[data-baseweb="tab"] {{
    font-weight: 600;
    font-size: 0.88rem;
}}

/* Footer */
.footer {{
    border-top: 1px solid {BORDER};
    color: {SLATE_400};
    text-align: center;
    padding: 1.4rem 0 0.6rem;
    font-size: 0.78rem;
    margin-top: 2.2rem;
}}
#MainMenu, footer {{visibility: hidden;}}
</style>
""", unsafe_allow_html=True)


# --------------------------- Data Layer ---------------------------
class ResearchData:
    """Loads and prepares the workbook used by the research dashboard."""
    def __init__(self, path):
        self.path = path

    def load(self):
        data = {
            "sector": pd.read_excel(self.path, sheet_name="Sector_Annual"),
            "bank_type": pd.read_excel(self.path, sheet_name="Sector_Bank_Type"),
            "banks": pd.read_excel(self.path, sheet_name="Selected_Banks"),
            "sources": pd.read_excel(self.path, sheet_name="Source_Log"),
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
    st.info("Check the workbook filename, repository location, and worksheet names.")
    st.stop()


# --------------------------- Helpers ---------------------------
def num(df, col):
    if col not in df.columns:
        return pd.Series(np.nan, index=df.index, dtype="float64")
    return pd.to_numeric(df[col], errors="coerce")


def pct(x):
    return f"{x:.2f}%" if pd.notna(x) else "N/A"


def kpi(label, value, foot, accent=PRIMARY, badge_html=""):
    st.markdown(f"""
    <div class="kpi-card" style="border-top-color:{accent}">
      <div class="kpi-label">{label}</div>
      <div class="kpi-value">{value}</div>
      <div class="kpi-foot">{badge_html}<span>{foot}</span></div>
    </div>""", unsafe_allow_html=True)


def section(title, subtitle=""):
    st.markdown(f'<div class="section-title">{title}</div>', unsafe_allow_html=True)
    if subtitle:
        st.markdown(f'<div class="section-sub">{subtitle}</div>', unsafe_allow_html=True)


def insight(text):
    st.markdown(f'<div class="insight-box"><strong>Research Insight</strong><br>{text}</div>', unsafe_allow_html=True)


def note(text):
    st.markdown(f'<div class="note-box"><strong>Methodological Note:</strong> {text}</div>', unsafe_allow_html=True)


def polish(fig, height=390):
    fig.update_layout(
        template="plotly_white",
        height=height,
        font=dict(family="Inter, sans-serif", color=SLATE_800, size=12),
        title_font=dict(family="Plus Jakarta Sans, sans-serif", size=15, color=SLATE_900),
        margin=dict(l=20, r=20, t=50, b=30),
        paper_bgcolor=SURFACE,
        plot_bgcolor=SURFACE,
        legend=dict(orientation="h", y=1.06, x=0, title_text=""),
        hovermode="x unified",
        hoverlabel=dict(bgcolor=SLATE_900, font_color="white", bordercolor=SLATE_900),
    )
    fig.update_xaxes(showgrid=False, zeroline=False, linecolor=BORDER, tickfont=dict(color=SLATE_600))
    fig.update_yaxes(gridcolor="#F1F5F9", zeroline=False, tickfont=dict(color=SLATE_600))
    return fig


def csv_download(frame, label, filename):
    st.download_button(
        label,
        frame.to_csv(index=False).encode("utf-8-sig"),
        file_name=filename,
        mime="text/csv",
        use_container_width=False,
    )


# --------------------------- Sidebar Navigation & Filters ---------------------------
with st.sidebar:
    st.markdown("### 🏦 BANGLADESH BANKING")
    st.caption("CREDIT RISK & FINANCIAL RESEARCH")
    st.divider()

    page = st.radio(
        "NAVIGATION",
        [
            "Executive Overview",
            "Banking Sector",
            "Selected Bank Analysis",
            "Financial Indicators",
            "Risk Relationships",
            "Data Quality & Sources",
            "Research Findings",
        ],
    )
    st.divider()

    st.markdown("### ANALYSIS FILTERS")
    bank_list = sorted(banks["Bank_Name"].dropna().unique().tolist())
    chosen_banks = st.multiselect("Selected banks", bank_list, default=bank_list)

    years = sorted(banks["Year"].dropna().astype(int).unique().tolist())
    if years:
        year_range = st.slider("Bank analysis period", min(years), max(years), (min(years), max(years)))
    else:
        year_range = (0, 9999)

    st.divider()
    st.markdown("### CHART CONTROLS")
    show_threshold = st.toggle("Show NPL risk threshold", value=True)
    risk_threshold = st.slider("Threshold level (%)", 2.0, 20.0, 5.0, 0.5, disabled=not show_threshold)

    st.divider()
    st.caption("Study coverage: Sector (2015–2025) | Selected banks (2019–2024)")

filtered = banks[
    banks["Bank_Name"].isin(chosen_banks) &
    banks["Year"].between(year_range[0], year_range[1])
].copy()

# --------------------------- Hero Banner ---------------------------
st.markdown(f"""
<div class="hero">
  <div class="hero-kicker">Bangladesh Banking Research Dashboard</div>
  <h1>Loan Default Risk &amp; Performance Analysis</h1>
  <p>Sector-level credit risk trends, bank-by-bank comparisons, and financial indicator relationships.</p>
  <div class="pill-row">
    <span class="pill">Active View: {page}</span>
    <span class="pill">Banks Selected: {len(chosen_banks)} of {len(bank_list)}</span>
    <span class="pill">Period: {year_range[0]}–{year_range[1]}</span>
    <span class="pill">Records: {len(filtered)} bank-years</span>
  </div>
</div>
""", unsafe_allow_html=True)


# =========================== 1. EXECUTIVE OVERVIEW ===========================
if page == "Executive Overview":
    section("Executive Overview", "High-level view of sector credit risk and selected-bank financial health.")

    sector_valid = sector.dropna(subset=["Gross_NPL_Ratio_pct_Calculated"]).sort_values("Year")
    latest = sector_valid.iloc[-1] if not sector_valid.empty else None
    latest_npl = num(sector_valid, "Gross_NPL_Ratio_pct_Calculated").iloc[-1] if latest is not None else np.nan

    delta_badge = ""
    if len(sector_valid) >= 2:
        prev_npl = num(sector_valid, "Gross_NPL_Ratio_pct_Calculated").iloc[-2]
        diff = latest_npl - prev_npl
        cls = "badge-up" if diff > 0 else "badge-down"
        sign = "+" if diff > 0 else ""
        delta_badge = f'<span class="{cls}">{sign}{diff:.2f} pp YoY</span>'

    avg_npl = num(filtered, "Gross_NPL_Ratio_pct_Calculated").mean()
    avg_roa = num(filtered, "ROA_pct_Calculated").mean()
    avg_prov = num(filtered, "Provision_Coverage_pct_Calculated").mean()

    c1, c2, c3, c4 = st.columns(4)
    with c1:
        kpi(
            "Latest Sector NPL",
            pct(latest_npl),
            f"Year {int(latest['Year'])}" if latest is not None else "Unavailable",
            accent=CRIMSON if pd.notna(latest_npl) and latest_npl >= risk_threshold else PRIMARY,
            badge_html=delta_badge,
        )
    with c2:
        kpi("Average Bank NPL", pct(avg_npl), f"Across {filtered['Bank_Name'].nunique()} selected banks", accent=AMBER)
    with c3:
        kpi("Average Bank ROA", pct(avg_roa), "Calculated return on assets", accent=EMERALD)
    with c4:
        kpi("Avg Provision Coverage", pct(avg_prov), "Project-calculated ratio", accent=TEAL)

    st.write("")
    left, right = st.columns([1.45, 1])

    with left:
        section("Sector NPL Trajectory", "Calculated sector ratio where total-loan data is available.")
        if not sector_valid.empty:
            fig = px.area(
                sector_valid,
                x="Year",
                y="Gross_NPL_Ratio_pct_Calculated",
                markers=True,
                labels={"Gross_NPL_Ratio_pct_Calculated": "NPL Ratio (%)"},
            )
            fig.update_traces(
                line=dict(color=PRIMARY, width=2.8),
                fillcolor="rgba(29, 78, 216, 0.10)",
                marker=dict(size=8, color=TEAL, line=dict(width=1.5, color="white")),
            )
            if show_threshold:
                fig.add_hline(
                    y=risk_threshold,
                    line_dash="dot",
                    line_color=CRIMSON,
                    annotation_text=f"Threshold ({risk_threshold:.1f}%)",
                    annotation_position="top left",
                )
            st.plotly_chart(polish(fig, 380), use_container_width=True)
        else:
            st.warning("No calculated sector NPL observations.")

    with
