import streamlit as st
import pandas as pd
import plotly.express as px

st.set_page_config(page_title="Zomato Insights", layout="wide")

df = pd.read_csv("zomato.csv", encoding="latin-1")
df_filtered = df[df["Currency"] == "Botswana Pula(P)"]

st.title("Zomato Restaurant Insights Dashboard")
st.markdown("Explore restaurant ratings, cost, and cuisine trends across cities.")

city_options = df_filtered["City"].unique()
selected_cities = st.multiselect("Filter by City", city_options, default=list(city_options))

filtered = df_filtered[df_filtered["City"].isin(selected_cities)]

col1, col2, col3 = st.columns(3)
col1.metric("Restaurants", len(filtered))
col2.metric("Avg Rating", round(filtered["Aggregate rating"].mean(), 2))
col3.metric("Avg Cost for Two", round(filtered["Average Cost for two"].mean(), 2))

tab1, tab2, tab3 = st.tabs(["Cost vs Rating", "Cuisine Ratings", "Map"])

with tab1:
    fig1 = px.scatter(filtered, x="Average Cost for two", y="Aggregate rating",
                       color="City", title="Cost vs Rating by City")
    st.plotly_chart(fig1, use_container_width=True)

with tab2:
    top_cuisines = filtered['Cuisines'].value_counts().head(10).index
    df_c = filtered[filtered['Cuisines'].isin(top_cuisines)]
    cuisine_avg = df_c.groupby('Cuisines')['Aggregate rating'].mean().reset_index()
    cuisine_avg = cuisine_avg.sort_values('Aggregate rating', ascending=True)
    fig2 = px.bar(cuisine_avg, x="Aggregate rating", y="Cuisines", orientation='h',
                  title="Average Rating by Cuisine",
                  color="Aggregate rating", color_continuous_scale="Blues")
    fig2.update_layout(yaxis_title="", xaxis_title="Average Rating", showlegend=False)
    fig2.update_coloraxes(showscale=False)
    st.plotly_chart(fig2, use_container_width=True)

with tab3:
    top_rated = filtered[filtered['Aggregate rating'] >= 4.5]
    fig3 = px.scatter_mapbox(top_rated, lat="Latitude", lon="Longitude",
                              hover_name="Restaurant Name", color="City",
                              zoom=10, mapbox_style="open-street-map")
    st.plotly_chart(fig3, use_container_width=True)