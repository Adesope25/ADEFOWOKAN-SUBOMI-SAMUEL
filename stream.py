import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt

st.set_page_config(page_title="Air Crashes Analysis", layout="wide")

st.title("✈️ Air Crashes Data Analysis (1908-2023)")

# Load dataset
@st.cache_data
def load_data():
    df = pd.read_csv("Airplane_Crashes_and_Fatalities_Since_1908.csv")
    df['Date'] = pd.to_datetime(df['Date'], errors='coerce')
    df['Year'] = df['Date'].dt.year
    return df

df = load_data()

# Sidebar filters
st.sidebar.header("Filters")
min_year, max_year = int(df['Year'].min()), int(df['Year'].max())
year_range = st.sidebar.slider("Select Year Range", min_year, max_year, (1950, 2023))

filtered_df = df[(df['Year'] >= year_range[0]) & (df['Year'] <= year_range[1])]

# Show raw data option
if st.sidebar.checkbox("Show Raw Data"):
    st.subheader("Raw Data Preview")
    st.write(filtered_df.head(20))

# Crashes per year
st.subheader("Crashes per Year")
crashes_per_year = filtered_df.groupby('Year').size()
st.line_chart(crashes_per_year)

# Fatalities per year
st.subheader("Fatalities per Year")
fatalities_per_year = filtered_df.groupby('Year')['Fatalities'].sum()
st.line_chart(fatalities_per_year)

# Top operators
st.subheader("Top 10 Operators by Crashes")
top_operators = filtered_df['Operator'].value_counts().head(10)
st.bar_chart(top_operators)

# Summary Stats
st.subheader("Summary Statistics")
st.write(filtered_df.describe(include='all'))