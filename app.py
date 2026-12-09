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

# --------------------------- Professional theme ---------------------------
NAVY = "#14263D"
BLUE = "#326A9A"
TEAL = "#168C88"
GOLD = "#C69A45"
INK = "#243449"
MUTED = "#718096"
BG = "#F3F6FA"
BORDER = "#E3E9F0"

st.markdown(f"""
<style>
@import url('https://fonts.googleapis.com/css2?family=DM+Sans:wght@400;500;600;700&family=Manrope:wght@500;600;700;800&display=swap');
html, body, [class*="css"] {{font-family:'DM Sans',sans-serif;}}
.stApp {{background:{BG}; color:{INK};}}
[data-testid="stSidebar"] {{background:linear-gradient(180deg,{NAVY},#1D3552);}}
[data-testid="stSidebar"] * {{color:#F5F8FC !important;}}
[data-testid="stSidebar"] [data-testid="stMarkdownContainer"] p {{color:#C8D3E0 !important;}}
.hero {{background:linear-gradient(115deg,{NAVY},#244766 72%,#286D78);border-radius:18px;padding:1.6rem 1.8rem;color:white;margin:.3rem 0 1.3rem;}}
.hero .kicker {{color:#D9B96F;font-size:.72rem;font-weight:700;letter-spacing:.14em;text-transform:uppercase;}}
.hero h1 {{color:white;font-family:Manrope,sans-serif;font-size:clamp(1.6rem,3vw,2.3rem);font-weight:800;margin:.4rem 0;}}
.hero p {{color:#D8E3EE;margin:0;font-size:.94rem;}}
.section-title {{color:{NAVY};font-family:Manrope,sans-serif;font-size:1.2rem;font-weight:800;margin:.6rem 0 .15rem;}}
.section-sub {{color:{MUTED};font-size:.83rem;margin-bottom:.8rem;}}
.kpi {{background:white;border:1px solid {BORDER};border-top:3px solid {BLUE};border-radius:13px;padding:1rem;min-height:118px;box-shadow:0 4px 15px rgba(28,48,72,.035);}}
.kpi-label {{color:{MUTED};font-size:.7rem;font-weight:700;letter-spacing:.06em;}}
.kpi-value {{color:{NAVY};font-family:Manrope,sans-serif;font-size:1.8rem;font-weight:800;margin-top:.3rem;}}
.kpi-foot {{color:#8491A2;font-size:.72rem;margin-top:.15rem;}}
.insight {{background:#EAF2F7;border:1px solid #D8E5EF;border-left:4px solid {TEAL};color:#29445D;padding:.9rem 1rem;border-radius:9px;margin:.5rem 0 1rem;font-size:.86rem;}}
.note {{background:#FFF8E9;border:1px solid #F0E1BD;color:#735B2B;padding:.8rem .95rem;border-radius:9px;font-size:.82rem;margin:.5rem 0 .9rem;}}
div[data-testid="stPlotlyChart"] {{background:white;border:1px solid {BORDER};border-radius:13px;padding:.3rem;}}
div[data-testid="stDataFrame"] {{border:1px solid {BORDER};border-radius:10px;overflow:hidden;}}
.footer {{border-top:1px solid {BORDER};color:#8491A2;text-align:center;padding:1.2rem 0 .5rem;font-size:.75rem;margin-top:2rem;}}
#MainMenu, footer {{visibility:hidden;}}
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


def kpi(label, value, foot, accent=BLUE):
    st.markdown(f"""
    <div class="kpi" style="border-top-color:{accent}">
      <div class="kpi-label">{label}</div>
      <div class="kpi-value">{value}</div>
      <div class="kpi-foot">{foot}</div>
    </div>""", unsafe_allow_html=True)


def section(title, subtitle=""):
    st.markdown(f'<div class="section-title">{title}</div>', unsafe_allow_html=True)
    if subtitle:
        st.markdown(f'<div class="section-sub">{subtitle}</div>', unsafe_allow_html=True)


def insight(text):
    st.markdown(f'<div class="insight"><b>Research insight</b><br>{text}</div>', unsafe_allow_html=True)


def note(text):
    st.markdown(f'<div class="note">{text}</div>', unsafe_allow_html=True)


def polish(fig, height=390):
    fig.update_layout(
        template="plotly_white", height=height,
        font=dict(family="DM Sans", color=INK, size=12),
        title_font=dict(family="Manrope", size=16, color=NAVY),
        margin=dict(l=20, r=20, t=60, b=30),
        paper_bgcolor="white", plot_bgcolor="white",
        legend=dict(orientation="h", y=1.02, x=0),
        hoverlabel=dict(bgcolor=NAVY, font_color="white")
    )
    fig.update_xaxes(showgrid=False, zeroline=False, linecolor=BORDER)
    fig.update_yaxes(gridcolor="#EDF1F5", zeroline=False)
    return fig


def csv_download(frame, label, filename):
    st.download_button(label, frame.to_csv(index=False).encode("utf-8-sig"),
                       file_name=filename, mime="text/csv")


# --------------------------- Sidebar ---------------------------
with st.sidebar:
    st.markdown("### 🏦 BANGLADESH BANKING")
    st.caption("RESEARCH • ANALYTICS • RISK")
    st.divider()
    page = st.radio("NAVIGATION", [
        "Executive Overview", "Banking Sector", "Selected Bank Analysis",
        "Financial Indicators", "Risk Relationships",
        "Data Quality & Sources", "Research Findings"
    ])
    st.divider()
    st.markdown("### ANALYSIS FILTERS")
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
    with cols[0]: kpi("LATEST SECTOR NPL", pct(latest_npl), f"Year {int(latest['Year'])}" if latest is not None else "Unavailable", BLUE)
    with cols[1]: kpi("SELECTED BANKS", str(filtered["Bank_Name"].nunique()), "Banks in current filter", TEAL)
    with cols[2]: kpi("AVERAGE BANK NPL", pct(avg_npl), "Selected bank-year observations", GOLD)
    with cols[3]: kpi("AVERAGE BANK ROA", pct(avg_roa), "Calculated ROA", BLUE)

    left, right = st.columns([1.5, 1])
    with left:
        section("Sector NPL trajectory", "Calculated sector ratio where total-loan data is available.")
        if not sector_valid.empty:
            fig = px.area(sector_valid, x="Year", y="Gross_NPL_Ratio_pct_Calculated",
                          markers=True, labels={"Gross_NPL_Ratio_pct_Calculated":"NPL ratio (%)"})
            fig.update_traces(line_color=BLUE, fillcolor="rgba(50,106,154,.12)", marker_color=TEAL)
            st.plotly_chart(polish(fig), use_container_width=True)
        else:
            st.warning("No calculated sector NPL observations.")
    with right:
        section("Average NPL by bank", "Current filter.")
        if not filtered.empty:
            avg = filtered.groupby("Bank_Name", as_index=False)["Gross_NPL_Ratio_pct_Calculated"].mean().sort_values("Gross_NPL_Ratio_pct_Calculated")
            fig = px.bar(avg, x="Gross_NPL_Ratio_pct_Calculated", y="Bank_Name", orientation="h",
                         color="Gross_NPL_Ratio_pct_Calculated", color_continuous_scale=["#B9D9D5",TEAL,NAVY])
            fig.update_layout(coloraxis_showscale=False)
            st.plotly_chart(polish(fig), use_container_width=True)
        else:
            st.info("Select at least one bank.")
    if len(sector_valid) > 1:
        first, last = sector_valid.iloc[0], sector_valid.iloc[-1]
        change = last["Gross_NPL_Ratio_pct_Calculated"] - first["Gross_NPL_Ratio_pct_Calculated"]
        insight(f"Available sector NPL observations changed by {change:.2f} percentage points between {int(first['Year'])} and {int(last['Year'])}. This is a descriptive trend, not a causal finding.")
    section("Selected-bank financial snapshot")
    if not filtered.empty:
        summary = filtered.groupby("Bank_Name").agg(
            Average_NPL=("Gross_NPL_Ratio_pct_Calculated","mean"),
            Average_ROA=("ROA_pct_Calculated","mean"),
            Average_ROE=("ROE_pct_Calculated","mean"),
            Average_Provision_Coverage=("Provision_Coverage_pct_Calculated","mean")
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
        fig = px.line(sector_valid, x="Year", y="Gross_NPL_Ratio_pct_Calculated",
                      markers=True, text="Gross_NPL_Ratio_pct_Calculated",
                      labels={"Gross_NPL_Ratio_pct_Calculated":"NPL ratio (%)"})
        fig.update_traces(line=dict(color=BLUE,width=3), marker=dict(size=9,color=TEAL),
                          texttemplate="%{text:.2f}%", textposition="top center")
        st.plotly_chart(polish(fig, 430), use_container_width=True)
        if len(sector_valid)>1:
            a,b=sector_valid.iloc[0],sector_valid.iloc[-1]
            insight(f"The available calculated sector NPL ratio moved from {a['Gross_NPL_Ratio_pct_Calculated']:.2f}% in {int(a['Year'])} to {b['Gross_NPL_Ratio_pct_Calculated']:.2f}% in {int(b['Year'])}.")
    note("Sector-level calculated NPL ratios are not available for every year. Missing denominators are not treated as zero.")
    section("Reported NPL ratio by bank type")
    if "Gross_NPL_Ratio_pct_Reported" in bank_type.columns:
        type_avg=bank_type.groupby("Bank_Type_As_Reported",dropna=False)["Gross_NPL_Ratio_pct_Reported"].mean().reset_index()
        type_avg=type_avg.dropna(subset=["Gross_NPL_Ratio_pct_Reported"])
        if not type_avg.empty:
            fig=px.bar(type_avg,x="Bank_Type_As_Reported",y="Gross_NPL_Ratio_pct_Reported",
                       color="Bank_Type_As_Reported",labels={"Gross_NPL_Ratio_pct_Reported":"Average reported NPL (%)"})
            st.plotly_chart(polish(fig,370),use_container_width=True)
    note("Bank-type total-loan data is unavailable. The chart therefore uses reported ratios, not recalculated ratios.")
    with st.expander("View sector annual data"): st.dataframe(sector,use_container_width=True,hide_index=True)
    with st.expander("View bank-type data"): st.dataframe(bank_type,use_container_width=True,hide_index=True)


# =========================== 3. BANK ANALYSIS ===========================
elif page == "Selected Bank Analysis":
    section("Selected Bank Analysis", "Compare the five selected private commercial banks over the chosen period.")
    if filtered.empty:
        st.warning("No observations match the current filters.")
    else:
        section("NPL ratio trend", "Calculated NPL ratio by bank and year.")
        fig=px.line(filtered.sort_values("Year"),x="Year",y="Gross_NPL_Ratio_pct_Calculated",
                    color="Bank_Name",markers=True,labels={"Gross_NPL_Ratio_pct_Calculated":"NPL ratio (%)"})
        st.plotly_chart(polish(fig,420),use_container_width=True)
        left,right=st.columns(2)
        with left:
            section("Average NPL comparison")
            avg=filtered.groupby("Bank_Name",as_index=False)["Gross_NPL_Ratio_pct_Calculated"].mean().sort_values("Gross_NPL_Ratio_pct_Calculated")
            fig=px.bar(avg,x="Gross_NPL_Ratio_pct_Calculated",y="Bank_Name",orientation="h",
                       color="Gross_NPL_Ratio_pct_Calculated",color_continuous_scale=["#B9D9D5",TEAL,NAVY])
            fig.update_layout(coloraxis_showscale=False)
            st.plotly_chart(polish(fig,350),use_container_width=True)
        with right:
            section("NPL distribution")
            fig=px.box(filtered,x="Bank_Name",y="Gross_NPL_Ratio_pct_Calculated",color="Bank_Name")
            st.plotly_chart(polish(fig,350),use_container_width=True)
        section("Comparative descriptive statistics")
        stats=filtered.groupby("Bank_Name").agg(
            Mean=("Gross_NPL_Ratio_pct_Calculated","mean"),
            Median=("Gross_NPL_Ratio_pct_Calculated","median"),
            Minimum=("Gross_NPL_Ratio_pct_Calculated","min"),
            Maximum=("Gross_NPL_Ratio_pct_Calculated","max"),
            Standard_Deviation=("Gross_NPL_Ratio_pct_Calculated","std"),
            Observations=("Gross_NPL_Ratio_pct_Calculated","count")
        ).round(2).reset_index()
        st.dataframe(stats,use_container_width=True,hide_index=True)
        csv_download(stats,"Download comparison table","bank_comparison.csv")


# =========================== 4. FINANCIAL INDICATORS ===========================
elif page == "Financial Indicators":
    section("Financial Performance", "Compare profitability and provision coverage across selected banks.")
    if filtered.empty:
        st.warning("No observations match the current filters.")
    else:
        indicator_map={"Return on Assets (ROA)":"ROA_pct_Calculated",
                       "Return on Equity (ROE)":"ROE_pct_Calculated",
                       "Provision Coverage":"Provision_Coverage_pct_Calculated"}
        choice=st.selectbox("Choose an indicator",list(indicator_map))
        col=indicator_map[choice]
        plot_data=filtered.copy()
        plot_data[col]=num(plot_data,col)
        plot_data=plot_data.dropna(subset=[col])
        if plot_data.empty:
            st.info("No non-missing values for this indicator in the selected period.")
        else:
            avg=plot_data.groupby("Bank_Name",as_index=False)[col].mean()
            section(f"{choice}: bank comparison")
            fig=px.bar(avg.sort_values(col),x=col,y="Bank_Name",orientation="h",
                       color=col,color_continuous_scale=["#C7DCEB",BLUE,NAVY])
            fig.update_layout(coloraxis_showscale=False)
            st.plotly_chart(polish(fig,380),use_container_width=True)
            section(f"{choice}: yearly trend")
            fig=px.line(plot_data.sort_values("Year"),x="Year",y=col,color="Bank_Name",markers=True)
            st.plotly_chart(polish(fig,390),use_container_width=True)
            st.dataframe(avg.round(2),use_container_width=True,hide_index=True)
    note("ROA and ROE use calculated values for consistent comparison. Provision Coverage is a project-calculated indicator, not automatically a regulatory adequacy ratio.")


# =========================== 5. RISK RELATIONSHIPS ===========================
elif page == "Risk Relationships":
    section("Risk Relationship Analysis", "Explore relationships among NPL ratio, profitability and provision coverage.")
    if filtered.empty:
        st.warning("Select at least one bank and a valid year range.")
    else:
        cols=["Gross_NPL_Ratio_pct_Calculated","ROA_pct_Calculated","ROE_pct_Calculated","Provision_Coverage_pct_Calculated"]
        labels={"Gross_NPL_Ratio_pct_Calculated":"NPL Ratio","ROA_pct_Calculated":"ROA",
                "ROE_pct_Calculated":"ROE","Provision_Coverage_pct_Calculated":"Provision Coverage"}
        corr=filtered[cols].apply(pd.to_numeric,errors="coerce").rename(columns=labels).corr()
        section("Dynamic correlation matrix","Recalculated from the currently selected banks and years.")
        fig=px.imshow(corr,text_auto=".2f",zmin=-1,zmax=1,color_continuous_scale="RdBu_r",aspect="auto")
        st.plotly_chart(polish(fig,420),use_container_width=True)
        st.caption(f"Current selection: {len(filtered)} bank-year records. Pairwise correlations use available observations.")
        section("Explore two indicators")
        x=st.selectbox("X-axis indicator",list(labels.values()),index=0)
        y=st.selectbox("Y-axis indicator",list(labels.values()),index=1)
        plot_data=filtered[cols].apply(pd.to_numeric,errors="coerce").rename(columns=labels)
        plot_data["Bank_Name"]=filtered["Bank_Name"].values
        plot_data["Year"]=filtered["Year"].values
        plot_data=plot_data.dropna(subset=[x,y])
        if not plot_data.empty:
            fig=px.scatter(plot_data,x=x,y=y,color="Bank_Name",hover_data=["Year"],trendline="ols")
            st.plotly_chart(polish(fig,420),use_container_width=True)
            r=plot_data[x].corr(plot_data[y])
            if pd.notna(r): insight(f"Pearson correlation between {x} and {y} for the current selection is {r:.2f}. This indicates association, not causation.")
        else:
            st.info("Not enough paired observations for this selection.")
    note("Filtered dashboard correlations can differ from the full-sample correlations reported in the research notebook.")


# =========================== 6. DATA QUALITY & SOURCES ===========================
elif page == "Data Quality & Sources":
    section("Data Quality & Source Transparency", "Inspect dataset coverage, missing values, duplicates and source documentation.")
    frames={"Sector Annual":sector,"Sector Bank Type":bank_type,"Selected Banks":banks,"Source Log":sources}
    total_cells=sum(df.size for df in frames.values())
    missing=sum(int(df.isna().sum().sum()) for df in frames.values())
    completeness=(100*(total_cells-missing)/total_cells) if total_cells else np.nan
    c1,c2,c3=st.columns(3)
    with c1: kpi("TOTAL RECORDS",f"{sum(len(df) for df in frames.values()):,}","Across four worksheets",BLUE)
    with c2: kpi("CELL COMPLETENESS",pct(completeness),"Non-missing cells / all cells",TEAL)
    with c3: kpi("MISSING CELLS",f"{missing:,}","Not replaced with zero",GOLD)
    section("Dataset structure")
    structure=pd.DataFrame([{"Dataset":name,"Rows":len(df),"Columns":len(df.columns),"Missing cells":int(df.isna().sum().sum())} for name,df in frames.items()])
    st.dataframe(structure,use_container_width=True,hide_index=True)
    section("Missing values by column")
    choice=st.selectbox("Dataset to inspect",list(frames))
    chosen=frames[choice]
    report=chosen.isna().sum().rename("Missing_Count").reset_index().rename(columns={"index":"Column"})
    report["Missing_Percent"]=(report["Missing_Count"]/len(chosen)*100).round(2) if len(chosen) else 0
    report=report[report["Missing_Count"]>0].sort_values("Missing_Count",ascending=False)
    if report.empty: st.success("No missing values in this worksheet.")
    else: st.dataframe(report,use_container_width=True,hide_index=True)
    section("Duplicate record check")
    duplicates=pd.DataFrame([{"Dataset":name,"Full-row duplicates":int(df.duplicated().sum())} for name,df in frames.items()])
    st.dataframe(duplicates,use_container_width=True,hide_index=True)
    section("Source log")
    st.dataframe(sources,use_container_width=True,hide_index=True)
    csv_download(sources,"Download source log","research_source_log.csv")
    note("Cell completeness is a structural check only. It does not independently establish the reliability or accuracy of the underlying sources.")


# =========================== 7. RESEARCH FINDINGS ===========================
elif page == "Research Findings":
    section("Research Findings & Interpretation", "Current-filter findings are calculated from the loaded dataset.")
    sector_valid=sector.dropna(subset=["Gross_NPL_Ratio_pct_Calculated"]).sort_values("Year")
    st.markdown("#### 1. Banking sector trend")
    if len(sector_valid)>1:
        a,b=sector_valid.iloc[0],sector_valid.iloc[-1]
        change=b["Gross_NPL_Ratio_pct_Calculated"]-a["Gross_NPL_Ratio_pct_Calculated"]
        st.write(f"Available calculated sector NPL ratio changed from **{a['Gross_NPL_Ratio_pct_Calculated']:.2f}%** in **{int(a['Year'])}** to **{b['Gross_NPL_Ratio_pct_Calculated']:.2f}%** in **{int(b['Year'])}**, a change of **{change:.2f} percentage points**.")
    else: st.info("Insufficient sector observations.")
    st.markdown("#### 2. Selected-bank comparison")
    if not filtered.empty:
        avg=filtered.groupby("Bank_Name")["Gross_NPL_Ratio_pct_Calculated"].mean().dropna().sort_values()
        if len(avg):
            st.write(f"In the current selection, **{avg.index[0]}** has the lowest average NPL ratio (**{avg.iloc[0]:.2f}%**) and **{avg.index[-1]}** the highest (**{avg.iloc[-1]:.2f}%**).")
        else: st.info("No NPL observations in current selection.")
    else: st.info("Select banks and years to generate findings.")
    st.markdown("#### 3. NPL and profitability relationships")
    if not filtered.empty:
        p=filtered[["Gross_NPL_Ratio_pct_Calculated","ROA_pct_Calculated","ROE_pct_Calculated"]].apply(pd.to_numeric,errors="coerce")
        r1=p["Gross_NPL_Ratio_pct_Calculated"].corr(p["ROA_pct_Calculated"])
        r2=p["Gross_NPL_Ratio_pct_Calculated"].corr(p["ROE_pct_Calculated"])
        st.write(f"Current-filter Pearson correlations: NPL vs ROA = **{r1:.2f}**; NPL vs ROE = **{r2:.2f}**." if pd.notna(r1) and pd.notna(r2) else "Insufficient paired observations to calculate both correlations.")
    st.markdown("#### 4. Interpretation and limitations")
    st.markdown("""
    - Correlation indicates association and does not prove causation.
    - The five selected private commercial banks do not represent all banks in Bangladesh.
    - Missing values remain missing and are not treated as zero.
    - Some regulatory NPL/provision values may use Solo basis while financial indicators may use Consolidated basis.
    - Reported and calculated ROA/ROE may differ because of reporting definitions or adjustments.
    - Classification and provisioning policy changes over time may affect comparability.
    - Sector-level calculated NPL ratios are unavailable for 2015–2019 due to missing total-loan data.
    """)


st.markdown("""
<div class="footer">
<b>Bangladesh Loan Default Risk Analysis</b><br>
Academic Research Dashboard · Python · Pandas · Plotly<br>
Descriptive and exploratory analysis based on the documented research dataset.
</div>
""", unsafe_allow_html=True)
