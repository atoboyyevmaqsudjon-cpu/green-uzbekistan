from __future__ import annotations

import pandas as pd
import plotly.express as px
import streamlit as st

from data import INDICATORS, fetch_indicator_data

st.set_page_config(
    page_title="Green Uzbekistan | Environmental Data Explorer",
    page_icon="🌱",
    layout="wide",
)

st.title("🌱 Green Uzbekistan")
st.subheader("Environmental Data Explorer")
st.write(
    "Explore selected environmental indicators for Uzbekistan using publicly "
    "available international data. Values are shown with their reporting year "
    "and original source."
)
st.caption(
    "Independent educational project · Data retrieved from the World Bank "
    "Indicators API · Not an official government monitoring service"
)

with st.sidebar:
    st.header("Explore the data")
    selected_code = st.selectbox(
        "Choose an indicator",
        options=list(INDICATORS),
        format_func=lambda code: INDICATORS[code]["label"],
    )
    start_year = st.slider("Starting year", min_value=1990, max_value=2026, value=2000)
    refresh = st.button("Refresh data", use_container_width=True)
    st.divider()
    st.caption("Data availability varies by indicator. The latest observation may not be from the current year.")

if refresh:
    st.cache_data.clear()

indicator = INDICATORS[selected_code]
st.markdown(f"### {indicator['label']}")
st.write(indicator["description"])
st.caption(f"Unit: {indicator['unit']} · Indicator code: {selected_code}")

@st.cache_data(ttl=21600)
def load_indicator_data(code: str):
    return fetch_indicator_data(code)

try:
    data = load_indicator_data(selected_code)
except Exception as exc:
    st.error(
        "The data provider could not be reached or returned an unexpected response. "
        "Please try again later."
    )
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

fig = px.line(
    data,
    x="year",
    y="value",
    markers=True,
    labels={"year": "Year", "value": indicator["unit"]},
    title=indicator["chart_title"],
)
fig.update_layout(hovermode="x unified", margin=dict(l=10, r=10, t=55, b=10))
st.plotly_chart(fig, use_container_width=True)

st.markdown("### Data table")
display_data = data[["year", "value"]].rename(
    columns={"year": "Year", "value": f"Value ({indicator['unit']})"}
)
st.dataframe(display_data, use_container_width=True, hide_index=True)
csv = data.to_csv(index=False).encode("utf-8")
st.download_button(
    "Download observations as CSV",
    data=csv,
    file_name=f"uzbekistan_{selected_code.lower().replace('.', '_')}.csv",
    mime="text/csv",
)

st.markdown("### About this indicator")
st.write(indicator["methodology"])
st.markdown(f"**Original source:** [World Bank Data]({indicator['source_url']})")
st.markdown(f"**API endpoint:** [View raw data]({indicator['api_url']})")
st.caption(
    "The World Bank API republishes data from the named source organizations. "
    "Check the original metadata and methodology before using these observations "
    "for research or policy decisions."
)

with st.expander("About Green Uzbekistan"):
    st.write(
        "Green Uzbekistan is an early-stage independent environmental education "
        "initiative. This explorer is an educational prototype, not a substitute "
        "for official measurements, professional analysis, or local monitoring."
    )
    st.markdown("[Project repository](https://github.com/atoboyyevmaqsudjon-cpu/green-uzbekistan)")
