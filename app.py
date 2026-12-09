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

    with right:
        section("Average NPL by Bank", f"Filtered period ({year_range[0]}–{year_range[1]}).")
        if not filtered.empty:
            avg = (
                filtered.groupby("Bank_Name", as_index=False)["Gross_NPL_Ratio_pct_Calculated"]
                .mean()
                .sort_values("Gross_NPL_Ratio_pct_Calculated")
            )
            fig = px.bar(
                avg,
                x="Gross_NPL_Ratio_pct_Calculated",
                y="Bank_Name",
                orientation="h",
                text="Gross_NPL_Ratio_pct_Calculated",
                color="Gross_NPL_Ratio_pct_Calculated",
                color_continuous_scale=["#CCFBF1", TEAL, PRIMARY, SLATE_900],
                labels={"Gross_NPL_Ratio_pct_Calculated": "Average NPL (%)", "Bank_Name": ""},
            )
            fig.update_traces(texttemplate="%{text:.2f}%", textposition="outside")
            fig.update_layout(coloraxis_showscale=False, hovermode="y unified")
            if show_threshold:
                fig.add_vline(x=risk_threshold, line_dash="dot", line_color=CRIMSON)
            st.plotly_chart(polish(fig, 380), use_container_width=True)
        else:
            st.info("Select at least one bank from the sidebar.")

    if len(sector_valid) > 1:
        first, last = sector_valid.iloc[0], sector_valid.iloc[-1]
        change = last["Gross_NPL_Ratio_pct_Calculated"] - first["Gross_NPL_Ratio_pct_Calculated"]
        insight(
            f"Available sector NPL observations changed by <strong>{change:+.2f} percentage points</strong> "
            f"between {int(first['Year'])} ({first['Gross_NPL_Ratio_pct_Calculated']:.2f}%) and "
            f"{int(last['Year'])} ({last['Gross_NPL_Ratio_pct_Calculated']:.2f}%). "
            "This reflects a descriptive trend rather than a causal finding."
        )

    section("Selected-Bank Financial Snapshot", "Summary averages across the active filter window.")
    if not filtered.empty:
        summary = (
            filtered.groupby("Bank_Name")
            .agg(
                Average_NPL=("Gross_NPL_Ratio_pct_Calculated", "mean"),
                Average_ROA=("ROA_pct_Calculated", "mean"),
                Average_ROE=("ROE_pct_Calculated", "mean"),
                Average_Provision_Coverage=("Provision_Coverage_pct_Calculated", "mean"),
            )
            .round(2)
            .reset_index()
        )
        max_npl = float(summary["Average_NPL"].max()) if summary["Average_NPL"].notna().any() else 10.0
        st.dataframe(
            summary,
            use_container_width=True,
            hide_index=True,
            column_config={
                "Bank_Name": st.column_config.TextColumn("Bank"),
                "Average_NPL": st.column_config.ProgressColumn(
                    "Avg NPL (%)", format="%.2f%%", min_value=0, max_value=max(max_npl, 10.0)
                ),
                "Average_ROA": st.column_config.NumberColumn("Avg ROA (%)", format="%.2f%%"),
                "Average_ROE": st.column_config.NumberColumn("Avg ROE (%)", format="%.2f%%"),
                "Average_Provision_Coverage": st.column_config.NumberColumn("Avg Provision Cov. (%)", format="%.2f%%"),
            },
        )
    else:
        st.info("No records match the current filters.")


# =========================== 2. BANKING SECTOR ===========================
elif page == "Banking Sector":
    section("Banking Sector Analysis", "Historical sector-level NPL ratios and reported bank-type comparison.")
    sector_valid = sector.dropna(subset=["Gross_NPL_Ratio_pct_Calculated"]).sort_values("Year")

    tab1, tab2, tab3 = st.tabs(["Sector NPL Trend", "Comparison by Bank Type", "Underlying Data"])

    with tab1:
        if not sector_valid.empty:
            fig = px.line(
                sector_valid,
                x="Year",
                y="Gross_NPL_Ratio_pct_Calculated",
                markers=True,
                text="Gross_NPL_Ratio_pct_Calculated",
                labels={"Gross_NPL_Ratio_pct_Calculated": "NPL Ratio (%)"},
            )
            fig.update_traces(
                line=dict(color=PRIMARY, width=3),
                marker=dict(size=9, color=TEAL, line=dict(width=1.5, color="white")),
                texttemplate="%{text:.2f}%",
                textposition="top center",
            )
            if show_threshold:
                fig.add_hline(y=risk_threshold, line_dash="dot", line_color=CRIMSON)
            st.plotly_chart(polish(fig, 440), use_container_width=True)
            if len(sector_valid) > 1:
                a, b = sector_valid.iloc[0], sector_valid.iloc[-1]
                insight(
                    f"The calculated sector NPL ratio moved from <strong>{a['Gross_NPL_Ratio_pct_Calculated']:.2f}%</strong> "
                    f"in {int(a['Year'])} to <strong>{b['Gross_NPL_Ratio_pct_Calculated']:.2f}%</strong> in {int(b['Year'])}."
                )
        else:
            st.warning("No calculated sector NPL observations available.")
        note("Sector-level calculated NPL ratios are not available for every year. Missing denominators are kept as missing, not zero.")

    with tab2:
        if "Gross_NPL_Ratio_pct_Reported" in bank_type.columns:
            type_avg = (
                bank_type.groupby("Bank_Type_As_Reported", dropna=False)["Gross_NPL_Ratio_pct_Reported"]
                .mean()
                .reset_index()
                .dropna(subset=["Gross_NPL_Ratio_pct_Reported"])
                .sort_values("Gross_NPL_Ratio_pct_Reported", ascending=False)
            )
            if not type_avg.empty:
                fig = px.bar(
                    type_avg,
                    x="Bank_Type_As_Reported",
                    y="Gross_NPL_Ratio_pct_Reported",
                    color="Bank_Type_As_Reported",
                    text="Gross_NPL_Ratio_pct_Reported",
                    color_discrete_sequence=CHART_PALETTE,
                    labels={"Gross_NPL_Ratio_pct_Reported": "Average Reported NPL (%)", "Bank_Type_As_Reported": "Bank Type"},
                )
                fig.update_traces(texttemplate="%{text:.2f}%", textposition="outside")
                fig.update_layout(showlegend=False)
                st.plotly_chart(polish(fig, 400), use_container_width=True)
        note("Bank-type total-loan data is unavailable, so this chart uses reported ratios rather than recalculated ratios.")

    with tab3:
        st.markdown("**Sector Annual Data**")
        st.dataframe(sector, use_container_width=True, hide_index=True)
        st.markdown("**Sector Bank-Type Data**")
        st.dataframe(bank_type, use_container_width=True, hide_index=True)


# =========================== 3. SELECTED BANK ANALYSIS ===========================
elif page == "Selected Bank Analysis":
    section("Selected Bank Analysis", "Compare private commercial banks over the chosen period.")
    if filtered.empty:
        st.warning("No observations match the current filters.")
    else:
        overlay_sector = st.toggle("Overlay sector average NPL line", value=True)

        tab1, tab2, tab3 = st.tabs(["Yearly Trend", "Distribution & Ranking", "Descriptive Statistics"])

        with tab1:
            fig = px.line(
                filtered.sort_values("Year"),
                x="Year",
                y="Gross_NPL_Ratio_pct_Calculated",
                color="Bank_Name",
                markers=True,
                color_discrete_sequence=CHART_PALETTE,
                labels={"Gross_NPL_Ratio_pct_Calculated": "NPL Ratio (%)"},
            )
            fig.update_traces(line=dict(width=2.5), marker=dict(size=7))

            if overlay_sector:
                sec_sub = sector[sector["Year"].between(year_range[0], year_range[1])].dropna(
                    subset=["Gross_NPL_Ratio_pct_Calculated"]
                )
                if not sec_sub.empty:
                    fig.add_trace(
                        go.Scatter(
                            x=sec_sub["Year"],
                            y=sec_sub["Gross_NPL_Ratio_pct_Calculated"],
                            mode="lines+markers",
                            name="Sector Average",
                            line=dict(color=SLATE_900, width=2.5, dash="dash"),
                            marker=dict(symbol="diamond", size=7, color=SLATE_900),
                        )
                    )
            if show_threshold:
                fig.add_hline(y=risk_threshold, line_dash="dot", line_color=CRIMSON)
            st.plotly_chart(polish(fig, 440), use_container_width=True)

        with tab2:
            left, right = st.columns(2)
            with left:
                section("Average NPL Ranking")
                avg = (
                    filtered.groupby("Bank_Name", as_index=False)["Gross_NPL_Ratio_pct_Calculated"]
                    .mean()
                    .sort_values("Gross_NPL_Ratio_pct_Calculated")
                )
                fig = px.bar(
                    avg,
                    x="Gross_NPL_Ratio_pct_Calculated",
                    y="Bank_Name",
                    orientation="h",
                    text="Gross_NPL_Ratio_pct_Calculated",
                    color="Gross_NPL_Ratio_pct_Calculated",
                    color_continuous_scale=["#CCFBF1", TEAL, PRIMARY, SLATE_900],
                    labels={"Gross_NPL_Ratio_pct_Calculated": "Average NPL (%)", "Bank_Name": ""},
                )
                fig.update_traces(texttemplate="%{text:.2f}%", textposition="outside")
                fig.update_layout(coloraxis_showscale=False, hovermode="y unified")
                st.plotly_chart(polish(fig, 370), use_container_width=True)

            with right:
                section("NPL Volatility & Spread")
                fig = px.box(
                    filtered,
                    x="Bank_Name",
                    y="Gross_NPL_Ratio_pct_Calculated",
                    color="Bank_Name",
                    points="all",
                    color_discrete_sequence=CHART_PALETTE,
                    labels={"Gross_NPL_Ratio_pct_Calculated": "NPL Ratio (%)", "Bank_Name": ""},
                )
                fig.update_layout(showlegend=False, hovermode="closest")
                st.plotly_chart(polish(fig, 370), use_container_width=True)

        with tab3:
            stats = (
                filtered.groupby("Bank_Name")
                .agg(
                    Mean=("Gross_NPL_Ratio_pct_Calculated", "mean"),
                    Median=("Gross_NPL_Ratio_pct_Calculated", "median"),
                    Minimum=("Gross_NPL_Ratio_pct_Calculated", "min"),
                    Maximum=("Gross_NPL_Ratio_pct_Calculated", "max"),
                    Std_Dev=("Gross_NPL_Ratio_pct_Calculated", "std"),
                    Observations=("Gross_NPL_Ratio_pct_Calculated", "count"),
                )
                .round(2)
                .reset_index()
            )
            st.dataframe(stats, use_container_width=True, hide_index=True)
            csv_download(stats, "Download comparison table (CSV)", "bank_comparison.csv")


# =========================== 4. FINANCIAL INDICATORS ===========================
elif page == "Financial Indicators":
    section("Financial Performance", "Compare profitability and provision coverage across selected banks.")
    if filtered.empty:
        st.warning("No observations match the current filters.")
    else:
        indicator_map = {
            "Return on Assets (ROA)": "ROA_pct_Calculated",
            "Return on Equity (ROE)": "ROE_pct_Calculated",
            "Provision Coverage": "Provision_Coverage_pct_Calculated",
        }
        c_sel, c_mode = st.columns([2, 1])
        with c_sel:
            choice = st.selectbox("Select financial indicator", list(indicator_map))
        with c_mode:
            chart_view = st.radio("Trend view", ["Line", "Grouped Bar"], horizontal=True)

        col = indicator_map[choice]
        plot_data = filtered.copy()
        plot_data[col] = num(plot_data, col)
        plot_data = plot_data.dropna(subset=[col])

        if plot_data.empty:
            st.info("No non-missing values for this indicator in the selected period.")
        else:
            left, right = st.columns([1, 1.35])
            with left:
                section(f"{choice}: Bank Average")
                avg = plot_data.groupby("Bank_Name", as_index=False)[col].mean().sort_values(col)
                fig = px.bar(
                    avg,
                    x=col,
                    y="Bank_Name",
                    orientation="h",
                    text=col,
                    color=col,
                    color_continuous_scale=["#DBEAFE", PRIMARY, SLATE_900],
                    labels={col: f"{choice} (%)", "Bank_Name": ""},
                )
                fig.update_traces(texttemplate="%{text:.2f}%", textposition="outside")
                fig.update_layout(coloraxis_showscale=False, hovermode="y unified")
                st.plotly_chart(polish(fig, 390), use_container_width=True)

            with right:
                section(f"{choice}: Yearly Trend")
                sorted_df = plot_data.sort_values("Year")
                if chart_view == "Line":
                    fig = px.line(
                        sorted_df,
                        x="Year",
                        y=col,
                        color="Bank_Name",
                        markers=True,
                        color_discrete_sequence=CHART_PALETTE,
                        labels={col: f"{choice} (%)"},
                    )
                    fig.update_traces(line=dict(width=2.5), marker=dict(size=7))
                else:
                    fig = px.bar(
                        sorted_df,
                        x="Year",
                        y=col,
                        color="Bank_Name",
                        barmode="group",
                        color_discrete_sequence=CHART_PALETTE,
                        labels={col: f"{choice} (%)"},
                    )
                st.plotly_chart(polish(fig, 390), use_container_width=True)

            st.dataframe(avg.round(2), use_container_width=True, hide_index=True)
    note("ROA and ROE use calculated values for consistent comparison. Provision Coverage is a project-calculated indicator, not automatically a regulatory adequacy ratio.")


# =========================== 5. RISK RELATIONSHIPS ===========================
elif page == "Risk Relationships":
    section("Risk Relationship Analysis", "Explore correlations and scatter relationships among credit risk and profitability.")
    if filtered.empty:
        st.warning("Select at least one bank and a valid year range.")
    else:
        cols = [
            "Gross_NPL_Ratio_pct_Calculated",
            "ROA_pct_Calculated",
            "ROE_pct_Calculated",
            "Provision_Coverage_pct_Calculated",
        ]
        labels = {
            "Gross_NPL_Ratio_pct_Calculated": "NPL Ratio",
            "ROA_pct_Calculated": "ROA",
            "ROE_pct_Calculated": "ROE",
            "Provision_Coverage_pct_Calculated": "Provision Coverage",
        }
        clean_df = filtered[cols].apply(pd.to_numeric, errors="coerce").rename(columns=labels)
        corr = clean_df.corr()

        tab1, tab2 = st.tabs(["Interactive Scatter Explorer", "Correlation Matrix"])

        with tab1:
            c1, c2, c3 = st.columns([1.2, 1.2, 1])
            with c1:
                x = st.selectbox("X-axis indicator", list(labels.values()), index=0)
            with c2:
                y = st.selectbox("Y-axis indicator", list(labels.values()), index=1)
            with c3:
                show_ols = st.toggle("Show OLS trendline", value=True)

            plot_data = clean_df.copy()
            plot_data["Bank_Name"] = filtered["Bank_Name"].values
            plot_data["Year"] = filtered["Year"].values
            plot_data = plot_data.dropna(subset=[x, y])

            if not plot_data.empty:
                try:
                    fig = px.scatter(
                        plot_data,
                        x=x,
                        y=y,
                        color="Bank_Name",
                        hover_data=["Year"],
                        trendline="ols" if show_ols else None,
                        color_discrete_sequence=CHART_PALETTE,
                    )
                except Exception:
                    fig = px.scatter(
                        plot_data,
                        x=x,
                        y=y,
                        color="Bank_Name",
                        hover_data=["Year"],
                        color_discrete_sequence=CHART_PALETTE,
                    )
                fig.update_traces(marker=dict(size=10, opacity=0.88, line=dict(width=1, color="white")))
                fig.update_layout(hovermode="closest")
                st.plotly_chart(polish(fig, 440), use_container_width=True)

                r = plot_data[x].corr(plot_data[y])
                if pd.notna(r):
                    insight(
                        f"Pearson correlation between <strong>{x}</strong> and <strong>{y}</strong> "
                        f"for the current selection is <strong>{r:.2f}</strong> (n = {len(plot_data)}). "
                        "This indicates statistical association, not causation."
                    )
            else:
                st.info("Not enough paired observations for this selection.")

        with tab2:
            fig = px.imshow(
                corr,
                text_auto=".2f",
                zmin=-1,
                zmax=1,
                color_continuous_scale="RdBu_r",
                aspect="auto",
            )
            fig.update_layout(hovermode="closest")
            st.plotly_chart(polish(fig, 430), use_container_width=True)
            st.caption(f"Current selection: {len(filtered)} bank-year records. Pairwise correlations use available observations.")

    note("Filtered dashboard correlations can differ from full-sample correlations reported in the research notebook.")


# =========================== 6. DATA QUALITY & SOURCES ===========================
elif page == "Data Quality & Sources":
    section("Data Quality & Source Transparency", "Inspect dataset coverage, missing values, duplicates, and documentation.")

    frames = {
        "Sector Annual": sector,
        "Sector Bank Type": bank_type,
        "Selected Banks": banks,
        "Source Log": sources,
    }
    total_cells = sum(df.size for df in frames.values())
    missing = sum(int(df.isna().sum().sum()) for df in frames.values())
    completeness = (100 * (total_cells - missing) / total_cells) if total_cells else np.nan

    c1, c2, c3 = st.columns(3)
    with c1:
        kpi("Total Records", f"{sum(len(df) for df in frames.values()):,}", "Across four worksheets", PRIMARY)
    with c2:
        kpi("Cell Completeness", pct(completeness), "Non-missing cells / all cells", EMERALD)
    with c3:
        kpi("Missing Cells", f"{missing:,}", "Preserved as missing (not zero)", AMBER)

    st.write("")
    tab1, tab2, tab3 = st.tabs(["Structure & Missingness", "Duplicate Check", "Source Log"])

    with tab1:
        structure = pd.DataFrame(
            [
                {"Dataset": name, "Rows": len(df), "Columns": len(df.columns), "Missing Cells": int(df.isna().sum().sum())}
                for name, df in frames.items()
            ]
        )
        st.dataframe(structure, use_container_width=True, hide_index=True)

        choice = st.selectbox("Inspect missing values by column", list(frames))
        chosen = frames[choice]
        report = chosen.isna().sum().rename("Missing_Count").reset_index().rename(columns={"index": "Column"})
        report["Missing_Percent"] = (report["Missing_Count"] / len(chosen) * 100).round(2) if len(chosen) else 0
        report = report[report["Missing_Count"] > 0].sort_values("Missing_Count", ascending=False)
        if report.empty:
            st.success("No missing values in this worksheet.")
        else:
            st.dataframe(report, use_container_width=True, hide_index=True)

    with tab2:
        duplicates = pd.DataFrame(
            [{"Dataset": name, "Full-Row Duplicates": int(df.duplicated().sum())} for name, df in frames.items()]
        )
        st.dataframe(duplicates, use_container_width=True, hide_index=True)

    with tab3:
        search_term = st.text_input("Search source log", placeholder="Filter by keyword, bank, or year...")
        src_view = sources.copy()
        if search_term:
            mask = src_view.astype(str).apply(lambda s: s.str.contains(search_term, case=False, na=False)).any(axis=1)
            src_view = src_view[mask]
        st.dataframe(src_view, use_container_width=True, hide_index=True)
        csv_download(src_view, "Download source log (CSV)", "research_source_log.csv")

    note("Cell completeness is a structural check only. It does not independently establish the reliability or accuracy of the underlying sources.")


# =========================== 7. RESEARCH FINDINGS ===========================
elif page == "Research Findings":
    section("Research Findings & Interpretation", "Summary findings calculated dynamically from the active filter selection.")
    sector_valid = sector.dropna(subset=["Gross_NPL_Ratio_pct_Calculated"]).sort_values("Year")

    c1, c2 = st.columns(2)
    with c1:
        st.markdown("#### 1. Banking Sector Trend")
        if len(sector_valid) > 1:
            a, b = sector_valid.iloc[0], sector_valid.iloc[-1]
            change = b["Gross_NPL_Ratio_pct_Calculated"] - a["Gross_NPL_Ratio_pct_Calculated"]
            st.write(
                f"Available calculated sector NPL ratio changed from **{a['Gross_NPL_Ratio_pct_Calculated']:.2f}%** "
                f"in **{int(a['Year'])}** to **{b['Gross_NPL_Ratio_pct_Calculated']:.2f}%** in **{int(b['Year'])}**, "
                f"a shift of **{change:+.2f} percentage points**."
            )
        else:
            st.info("Insufficient sector observations.")

        st.markdown("#### 3. NPL & Profitability Relationships")
        if not filtered.empty:
            p = filtered[["Gross_NPL_Ratio_pct_Calculated", "ROA_pct_Calculated", "ROE_pct_Calculated"]].apply(
                pd.to_numeric, errors="coerce"
            )
            r1 = p["Gross_NPL_Ratio_pct_Calculated"].corr(p["ROA_pct_Calculated"])
            r2 = p["Gross_NPL_Ratio_pct_Calculated"].corr(p["ROE_pct_Calculated"])
            if pd.notna(r1) and pd.notna(r2):
                st.write(f"Current-filter Pearson correlations: NPL vs ROA = **{r1:.2f}**; NPL vs ROE = **{r2:.2f}**.")
            else:
                st.info("Insufficient paired observations to calculate both correlations.")

    with c2:
        st.markdown("#### 2. Selected-Bank Comparison")
        if not filtered.empty:
            avg = filtered.groupby("Bank_Name")["Gross_NPL_Ratio_pct_Calculated"].mean().dropna().sort_values()
            if len(avg):
                st.write(
                    f"In the current selection, **{avg.index[0]}** has the lowest average NPL ratio "
                    f"(**{avg.iloc[0]:.2f}%**) and **{avg.index[-1]}** has the highest (**{avg.iloc[-1]:.2f}%**)."
                )
            else:
                st.info("No NPL observations in current selection.")
        else:
            st.info("Select banks and years to generate findings.")

    st.divider()
    st.markdown("#### 4. Interpretation & Limitations")
    st.markdown("""
    - Correlation indicates association and does not prove causation.
    - The five selected private commercial banks do not represent all banks in Bangladesh.
    - Missing values remain missing and are not treated as zero.
    - Some regulatory NPL and provision values may use a Solo basis while financial indicators may use a Consolidated basis.
    - Reported and calculated ROA/ROE may differ because of reporting definitions or adjustments.
    - Classification and provisioning policy changes over time may affect comparability.
    - Sector-level calculated NPL ratios are unavailable for 2015–2019 due to missing total-loan data.
    """)


# --------------------------- Footer ---------------------------
st.markdown("""
<div class="footer">
<strong>Bangladesh Loan Default Risk Analysis</strong><br>
Academic Research Dashboard · Python · Pandas · Plotly<br>
Descriptive and exploratory analysis based on the documented research dataset.
</div>
""", unsafe_allow_html=True)
