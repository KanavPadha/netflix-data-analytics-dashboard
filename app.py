import streamlit as st
import pandas as pd
import plotly.express as px

# ---------- PAGE CONFIG ----------
st.set_page_config(page_title="Netflix Analytics Dashboard", layout="wide")

# ---------- CRYSTAL / GLASS UI STYLE ----------
st.markdown("""
<style>
[data-testid="stAppViewContainer"] {
background: linear-gradient(135deg,#0f2027,#203a43,#2c5364);
color:white;
}

.block-container {
background: rgba(255,255,255,0.05);
padding:20px;
border-radius:15px;
backdrop-filter: blur(10px);
}

[data-testid="stMetricValue"] {
font-size:28px;
color:#00ffe0;
}

h1, h2, h3 {
color:white;
}
</style>
""", unsafe_allow_html=True)

# ---------- TITLE ----------
st.title("📊 Netflix Data Analytics Dashboard")

# ---------- LOAD DATA ----------
df = pd.read_csv("netflix_titles.csv")

df = df.dropna(subset=["country"])

# ---------- SIDEBAR FILTERS ----------
st.sidebar.header("Filters")

type_filter = st.sidebar.multiselect(
"Select Content Type",
options=df["type"].unique(),
default=df["type"].unique()
)

df = df[df["type"].isin(type_filter)]

# ---------- KPI METRICS ----------
st.subheader("Platform Overview")

col1, col2, col3, col4 = st.columns(4)

total_titles = len(df)
movies = len(df[df["type"] == "Movie"])
tvshows = len(df[df["type"] == "TV Show"])
countries = df["country"].nunique()

col1.metric("Total Titles", total_titles)
col2.metric("Movies", movies)
col3.metric("TV Shows", tvshows)
col4.metric("Countries", countries)

# ---------- CHART ROW 1 ----------
col1, col2 = st.columns(2)

with col1:

    fig1 = px.pie(
        df,
        names="type",
        title="Movies vs TV Shows",
        color_discrete_sequence=px.colors.sequential.RdBu
    )

    st.plotly_chart(fig1, use_container_width=True)

with col2:

    country_data = df["country"].value_counts().head(10)

    fig2 = px.bar(
        x=country_data.index,
        y=country_data.values,
        title="Top 10 Countries Producing Netflix Content",
        labels={"x":"Country","y":"Number of Titles"},
        color=country_data.values,
        color_continuous_scale="blues"
    )

    st.plotly_chart(fig2, use_container_width=True)

# ---------- CHART ROW 2 ----------
col3, col4 = st.columns(2)

with col3:

    year_data = df["release_year"].value_counts().sort_index()

    fig3 = px.line(
        x=year_data.index,
        y=year_data.values,
        title="Content Growth Over Years"
    )

    st.plotly_chart(fig3, use_container_width=True)

with col4:

    fig4 = px.histogram(
        df,
        x="release_year",
        title="Distribution of Content by Release Year",
        color_discrete_sequence=["#00C9A7"]
    )

    st.plotly_chart(fig4, use_container_width=True)

# ---------- GENRE ANALYSIS ----------
st.subheader("Genre Analysis")

genre_data = df["listed_in"].str.split(", ").explode()

top_genres = genre_data.value_counts().head(10)

fig5 = px.bar(
    x=top_genres.index,
    y=top_genres.values,
    title="Top Netflix Genres",
    labels={"x":"Genre","y":"Number of Titles"},
    color=top_genres.values,
    color_continuous_scale="viridis"
)

st.plotly_chart(fig5, use_container_width=True)

# ---------- MOVIE DURATION ANALYSIS ----------
st.subheader("Movie Duration Analysis")

movie_df = df[df["type"] == "Movie"].copy()

movie_df["duration_int"] = movie_df["duration"].str.replace(" min","",regex=False)

movie_df["duration_int"] = pd.to_numeric(movie_df["duration_int"], errors="coerce")

fig6 = px.histogram(
    movie_df,
    x="duration_int",
    nbins=30,
    title="Distribution of Movie Durations",
    labels={"duration_int":"Duration (minutes)"}
)

st.plotly_chart(fig6, use_container_width=True)

# ---------- GLOBAL MAP ----------
st.subheader("Global Content Distribution")

country_map = df["country"].value_counts().reset_index()

country_map.columns = ["country","count"]

fig7 = px.choropleth(
    country_map,
    locations="country",
    locationmode="country names",
    color="count",
    title="Netflix Content by Country",
    color_continuous_scale="plasma"
)

st.plotly_chart(fig7, use_container_width=True)

# ---------- DATA INSIGHTS ----------
st.subheader("Data Insights")

most_common_genre = genre_data.value_counts().idxmax()

top_country = df["country"].value_counts().idxmax()

avg_duration = movie_df["duration_int"].mean()

st.write("Most popular genre:", most_common_genre)
st.write("Country producing most Netflix content:", top_country)
st.write("Average movie duration:", round(avg_duration,2), "minutes")