import streamlit as st
import pandas as pd

# Load scraped quotes from CSV
df = pd.read_csv("quotes.csv")

st.set_page_config(page_title="Quotes Scraper", page_icon="✨", layout="wide")

st.title("📖 Quotes Scraper App")
st.write("Browse and search quotes scraped from the web.")

# Sidebar filters
st.sidebar.header("🔍 Filters")
author_filter = st.sidebar.text_input("Filter by Author")
quote_filter = st.sidebar.text_input("Search in Quote")

# Apply filters
filtered_df = df.copy()

if author_filter:
    filtered_df = filtered_df[filtered_df["Author"].str.contains(author_filter, case=False, na=False)]

if quote_filter:
    filtered_df = filtered_df[filtered_df["Quote"].str.contains(quote_filter, case=False, na=False)]

# Show results
st.subheader(f"Found {len(filtered_df)} quotes")
st.dataframe(filtered_df, use_container_width=True)

# Random quote button
if st.button("✨ Show me a random quote"):
    random_row = filtered_df.sample(1).iloc[0]
    st.success(f"**{random_row['Quote']}** — *{random_row['Author']}*")
