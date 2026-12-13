from __future__ import annotations

import pandas as pd
import plotly.express as px
import streamlit as st

from data import INDICATORS, fetch_indicator_data

st.set_page_config(
    page_title="Green Uzbekistan | Environmental Data Explorer",
    page_icon="🌱",
    layout="wide",
    initial_sidebar_state="expanded",
)

# Images are hosted on Wikimedia Commons. Attribution and license links are
# displayed below the visual gallery.
URUNGACH_IMAGE = "https://upload.wikimedia.org/wikipedia/commons/thumb/c/cb/%D0%92%D0%B8%D0%B4_%D0%9D%D0%B8%D0%B6%D0%BD%D0%B8%D0%B9_%D0%A3%D1%80%D1%83%D0%BD%D0%B3%D0%B0%D1%87.jpg/1280px-%D0%92%D0%B8%D0%B4_%D0%9D%D0%B8%D0%B6%D0%BD%D0%B8%D0%B9_%D0%A3%D1%80%D1%83%D0%BD%D0%B3%D0%B0%D1%87.jpg"
ARAL_IMAGE = "https://upload.wikimedia.org/wikipedia/commons/thumb/8/8a/Graveyard_of_Ships_%28Aral_sea%29.jpg/1280px-Graveyard_of_Ships_%28Aral_sea%29.jpg"

st.markdown(
    """
    <style>
    :root { --green: #0b6b45; --deep: #06452f; --mint: #eaf5ee; }
    .stApp {
        background: linear-gradient(180deg, #f5faf6 0%, #ffffff 38%, #f7fbf8 100%);
        color: #18352a;
    }
    [data-testid="stHeader"] { background: rgba(245,250,246,.88); }
    [data-testid="stSidebar"] {
        background: linear-gradient(180deg, #e7f3eb 0%, #f5faf6 100%);
        border-right: 1px solid #d7e8dc;
    }
    [data-testid="stSidebar"] * { color: #173e2c; }
    .block-container { padding-top: 1.5rem; padding-bottom: 3rem; max-width: 1180px; }
    .hero {
        position: relative; overflow: hidden; border-radius: 24px;
        min-height: 310px; padding: 42px 38px; margin: 4px 0 26px;
        display: flex; flex-direction: column; justify-content: flex-end;
        background-image: linear-gradient(90deg, rgba(3,39,27,.88), rgba(3,55,37,.52), rgba(3,55,37,.10)),
          url("https://upload.wikimedia.org/wikipedia/commons/thumb/c/cb/%D0%92%D0%B8%D0%B4_%D0%9D%D0%B8%D0%B6%D0%BD%D0%B8%D0%B9_%D0%A3%D1%80%D1%83%D0%BD%D0%B3%D0%B0%D1%87.jpg/1280px-%D0%92%D0%B8%D0%B4_%D0%9D%D0%B8%D0%B6%D0%BD%D0%B8%D0%B9_%D0%A3%D1%80%D1%83%D0%BD%D0%B3%D0%B0%D1%87.jpg");
        background-size: cover; background-position: center 48%;
        box-shadow: 0 12px 34px rgba(10,65,42,.14);
    }
    .hero-kicker { color: #bfe9ce; font-size: .82rem; font-weight: 700; letter-spacing: .13em; text-transform: uppercase; }
    .hero h1 { color: #fff; font-size: clamp(2.1rem, 5vw, 3.7rem); line-height: 1.04; margin: 10px 0; }
    .hero p { color: #edf8f0; max-width: 650px; font-size: 1.06rem; margin: 0; }
    .section-label { color: #0b6b45; font-size: .78rem; letter-spacing: .12em; font-weight: 800; text-transform: uppercase; margin: 1.1rem 0 .35rem; }
    .intro-card {
        background: #ffffff; border: 1px solid #dcebe0; border-radius: 18px;
        padding: 18px 20px; box-shadow: 0 5px 18px rgba(12,70,44,.045);
    }
    div[data-testid="stMetric"] {
        background: #fff; border: 1px solid #dcebe0; padding: 16px 18px;
        border-radius: 16px; box-shadow: 0 4px 16px rgba(12,70,44,.04);
    }
    div[data-testid="stMetricLabel"] { color: #587263; }
    div[data-testid="stMetricValue"] { color: #0b6b45; }
    .photo-caption { font-size: .82rem; color: #5c7567; margin-top: -.3rem; }
    .stButton button, .stDownloadButton button {
        background: #0b6b45; color: white; border: 0; border-radius: 10px;
        font-weight: 650; min-height: 2.65rem;
    }
    .stButton button:hover, .stDownloadButton button:hover {
        background: #06452f; color: white; border: 0;
    }
    a { color: #08764c !important; }
    @media (max-width: 700px) {
        .block-container { padding: .8rem .8rem 2rem; }
        .hero { min-height: 270px; padding: 26px 22px; border-radius: 18px; }
        .hero p { font-size: .95rem; }
    }
    </style>
    """,
    unsafe_allow_html=True,
)

st.markdown(
    """
    <section class="hero">
      <div class="hero-kicker">Uzbekistan · Environment · Open data</div>
      <h1>Green Uzbekistan</h1>
      <p>Explore environmental indicators, understand the challenges, and support a more sustainable future through accessible data.</p>
    </section>
    """,
    unsafe_allow_html=True,
)

st.markdown(
    """
    <div class="intro-card">
      <strong>Environmental Data Explorer</strong><br>
      Explore selected environmental indicators for Uzbekistan using publicly available international data.
      <div style="margin-top:9px;color:#638071;font-size:.84rem;">
        Independent educational project · World Bank Indicators API · Not an official government monitoring service
      </div>
    </div>
    """,
    unsafe_allow_html=True,
)

st.markdown('<div class="section-label">Discover Uzbekistan</div>', unsafe_allow_html=True)
photo_left, photo_right = st.columns(2, gap="large")
with photo_left:
    st.image(URUNGACH_IMAGE, use_container_width=True)
    st.markdown("**Lower Urungach Lake · Tashkent Region**")
    st.markdown('<div class="photo-caption">A protected natural landscape in the Ugam-Chatkal area. Photo: Arina Pan · CC BY-SA 4.0.</div>', unsafe_allow_html=True)
with photo_right:
    st.image(ARAL_IMAGE, use_container_width=True)
    st.markdown("**Ship graveyard · Aral Sea**")
    st.markdown('<div class="photo-caption">The former seabed near the Aral Sea. Photo: Mirfayzbek Abdullayev · CC0.</div>', unsafe_allow_html=True)

with st.sidebar:
    st.markdown("## 🌿 Explore data")
    st.caption("Choose an environmental indicator and reporting period.")
    selected_code = st.selectbox(
        "Environmental indicator",
        options=list(INDICATORS),
        format_func=lambda code: INDICATORS[code]["label"],
    )
    start_year = st.slider("Starting year", min_value=1990, max_value=2026, value=2000)
    refresh = st.button("↻ Refresh data", use_container_width=True)
    st.divider()
    st.markdown("**Project links**")
    st.markdown("[Open project website](https://green-uzbekistan.streamlit.app/)")
    st.markdown("[GitHub repository](https://github.com/atoboyyevmaqsudjon-cpu/green-uzbekistan)")
    st.caption("Data availability varies by indicator. The latest observation may not be from the current year.")

if refresh:
    st.cache_data.clear()

indicator = INDICATORS[selected_code]
st.markdown('<div class="section-label">Selected indicator</div>', unsafe_allow_html=True)
st.subheader(indicator["label"])
st.write(indicator["description"])
st.caption(f"Unit: {indicator['unit']} · World Bank indicator code: {selected_code}")

@st.cache_data(ttl=21600)
def load_indicator_data(code: str):
    return fetch_indicator_data(code)

try:
    data = load_indicator_data(selected_code)
except Exception as exc:
    st.error("The data provider could not be reached or returned an unexpected response. Please try again later.")
    st.caption(f"Technical detail: {exc}")
    st.stop()

if data.empty:
    st.warning("No observations are currently available for this indicator.")
    st.markdown(f"[Open the original World Bank indicator page]({indicator['source_url']})")
    st.stop()

data = data.loc[data["year"] >= start_year].sort_values("year")
if data.empty:
    st.info("There are no observations in the selected year range.")
    st.stop()

latest = data.iloc[-1]
metric_col, year_col, source_col = st.columns(3)
metric_col.metric("Latest reported value", f"{latest['value']:,.2f} {indicator['unit']}")
year_col.metric("Reporting year", str(int(latest["year"])))
source_col.metric("Observations shown", f"{len(data):,}")

st.markdown('<div class="section-label">Data visualization</div>', unsafe_allow_html=True)
fig = px.line(
    data, x="year", y="value", markers=True,
    labels={"year": "Year", "value": indicator["unit"]},
    title=indicator["chart_title"],
)
fig.update_traces(line=dict(color="#0b8054", width=3), marker=dict(size=7, color="#0b8054"))
fig.update_layout(
    hovermode="x unified", margin=dict(l=10, r=10, t=55, b=10),
    paper_bgcolor="rgba(255,255,255,0)", plot_bgcolor="rgba(255,255,255,0)",
    font=dict(color="#244536"), xaxis=dict(showgrid=False),
    yaxis=dict(gridcolor="#e4eee7"),
)
st.plotly_chart(fig, use_container_width=True)

st.markdown('<div class="section-label">Explore the observations</div>', unsafe_allow_html=True)
st.dataframe(
    data[["year", "value"]].rename(columns={"year": "Year", "value": f"Value ({indicator['unit']})"}),
    use_container_width=True,
    hide_index=True,
)
csv = data.to_csv(index=False).encode("utf-8")
st.download_button(
    "↓ Download observations as CSV",
    data=csv,
    file_name=f"uzbekistan_{selected_code.lower().replace('.', '_')}.csv",
    mime="text/csv",
)

st.markdown('<div class="section-label">Methodology and sources</div>', unsafe_allow_html=True)
with st.expander("About this indicator and its methodology"):
    st.write(indicator["methodology"])
    st.markdown(f"**Original source:** [World Bank Data]({indicator['source_url']})")
    st.markdown(f"**API endpoint:** [View raw data]({indicator['api_url']})")
    st.caption("The World Bank API republishes data from the named source organizations. Check the original metadata and methodology before using these observations for research or policy decisions.")

with st.expander("Photo credits and licenses"):
    st.markdown("- Lower Urungach Lake: [Arina Pan, Wikimedia Commons](https://commons.wikimedia.org/wiki/File:Вид_Нижний_Урунгач.jpg), licensed under [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/).")
    st.markdown("- Aral Sea ship graveyard: [Mirfayzbek Abdullayev, Wikimedia Commons](https://commons.wikimedia.org/wiki/File:Graveyard_of_Ships_(Aral_sea).jpg), dedicated under [CC0 1.0](https://creativecommons.org/publicdomain/zero/1.0/).")

with st.expander("About Green Uzbekistan"):
    st.write("Green Uzbekistan is an early-stage independent environmental education initiative. This explorer is an educational prototype, not a substitute for official measurements, professional analysis, or local monitoring.")
    st.markdown("[Project repository](https://github.com/atoyboyevmaqsudjon-cpu/green-uzbekistan)")
