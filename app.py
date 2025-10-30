import streamlit as st
import pandas as pd
import plotly.express as px
import requests

st.set_page_config(page_title="COVID-19 Live Tracker", layout="wide")

st.title("🦠 COVID-19 Live Tracker Dashboard")
st.markdown("Data Source: [disease.sh](https://disease.sh) – Updated in Real Time")

# -------------------- Fetch global data --------------------
global_url = "https://disease.sh/v3/covid-19/all"
country_url = "https://disease.sh/v3/covid-19/countries"

try:
    global_data = requests.get(global_url).json()
    country_data = requests.get(country_url).json()
except Exception as e:
    st.error("Error fetching data.")
    st.stop()

# -------------------- Global Summary --------------------
st.subheader("🌍 Global Statistics")
col1, col2, col3 = st.columns(3)
col1.metric("Total Cases", f"{global_data['cases']:,}")
col2.metric("Total Deaths", f"{global_data['deaths']:,}")
col3.metric("Total Recovered", f"{global_data['recovered']:,}")

# -------------------- Country Data --------------------
df = pd.DataFrame(country_data)
df = df[["country", "cases", "todayCases", "deaths", "todayDeaths", "recovered", "active", "critical", "casesPerOneMillion", "countryInfo"]]

# Add flag images
df["flag"] = df["countryInfo"].apply(lambda x: x.get("flag"))

# Country selector
st.subheader("📍 Country-wise Data")
country = st.selectbox("Select a Country", df["country"].sort_values())

country_stats = df[df["country"] == country].iloc[0]
st.image(country_stats["flag"], width=100)
st.metric("Total Cases", f"{country_stats['cases']:,}")
st.metric("Total Deaths", f"{country_stats['deaths']:,}")
st.metric("Recovered", f"{country_stats['recovered']:,}")
st.metric("Active", f"{country_stats['active']:,}")
st.metric("Critical", f"{country_stats['critical']:,}")

# -------------------- Visualization --------------------
st.subheader("📊 Cases by Country")
fig = px.bar(df.sort_values("cases", ascending=False)[:20],
             x="cases", y="country",
             title="Top 20 Countries by Total Cases",
             orientation="h", color="cases",
             color_continuous_scale="Reds")
st.plotly_chart(fig, use_container_width=True)

# -------------------- Map View --------------------
st.subheader("🗺️ Global Spread Map")
fig_map = px.scatter_geo(df,
                         locations="country",
                         locationmode="country names",
                         color="cases",
                         size="cases",
                         hover_name="country",
                         title="Global COVID-19 Cases",
                         color_continuous_scale="Reds")
st.plotly_chart(fig_map, use_container_width=True)

st.caption("Created by Thanzim — Data Science + Web Dev Project 🚀")
