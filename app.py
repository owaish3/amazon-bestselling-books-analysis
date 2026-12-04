

import streamlit as st
import pandas as pd
import plotly.express as px
from pathlib import Path

# --------------------------------------------------
# PAGE CONFIGURATION
# --------------------------------------------------

st.set_page_config(
    page_title="Amazon Books Analytics",
    page_icon="📚",
    layout="wide"
)

# --------------------------------------------------
# CUSTOM DESIGN
# --------------------------------------------------

st.markdown("""
<style>
.stApp {
    background: #0b1120;
    color: #f8fafc;
}
.block-container {
    padding-top: 2rem;
}
h1, h2, h3, p, label {
    color: #f8fafc !important;
}
[data-testid="stMetric"] {
    background: linear-gradient(135deg, #1e293b, #172554);
    padding: 20px;
    border-radius: 14px;
    border: 1px solid #334155;
}
[data-testid="stMetricValue"] {
    color: #38bdf8;
}
section[data-testid="stSidebar"] {
    background: #111c30;
}
div[data-testid="stPlotlyChart"] {
    background: #111827;
    border-radius: 12px;
    padding: 8px;
}
</style>
""", unsafe_allow_html=True)

# --------------------------------------------------
# LOAD DATA
# --------------------------------------------------

DATA_PATH = Path(__file__).parent / "dataset" / "amazon_books.csv"

st.title("📚 Amazon Bestselling Books Analytics")
st.markdown(
    "### Discover trends, ratings, authors and book prices"
)
st.caption("Dataset period: 2009–2019")

if not DATA_PATH.exists() or DATA_PATH.stat().st_size == 0:
    st.error("Dataset missing. Check dataset/amazon_books.csv")
    st.stop()

try:
    df = pd.read_csv(DATA_PATH)
except Exception as error:
    st.error("Unable to load dataset: " + str(error))
    st.stop()

required = [
    "Name", "Author", "User Rating",
    "Reviews", "Price", "Year", "Genre"
]

missing = [col for col in required if col not in df.columns]

if missing:
    st.error("Missing columns: " + ", ".join(missing))
    st.stop()

df = df.dropna(subset=required).copy()

for col in ["User Rating", "Reviews", "Price", "Year"]:
    df[col] = pd.to_numeric(df[col], errors="coerce")

df = df.dropna(subset=["User Rating", "Reviews", "Price", "Year"])

df["Year"] = df["Year"].astype(int)

# --------------------------------------------------
# SIDEBAR FILTERS
# --------------------------------------------------

st.sidebar.title("🔎 Dashboard Filters")

years = sorted(df["Year"].unique())

selected_years = st.sidebar.multiselect(
    "Select years",
    years,
    default=years
)

genres = sorted(df["Genre"].unique())

selected_genres = st.sidebar.multiselect(
    "Select genres",
    genres,
    default=genres
)

authors = sorted(df["Author"].unique())

selected_authors = st.sidebar.multiselect(
    "Select authors (optional)",
    authors,
    default=[]
)

min_price = float(df["Price"].min())
max_price = float(df["Price"].max())

price_range = st.sidebar.slider(
    "Book price range ($)",
    min_value=min_price,
    max_value=max_price,
    value=(min_price, max_price)
)

# Apply filters

filtered = df[
    df["Year"].isin(selected_years)
    & df["Genre"].isin(selected_genres)
    & df["Price"].between(price_range[0], price_range[1])
]

if selected_authors:
    filtered = filtered[
        filtered["Author"].isin(selected_authors)
    ]

if filtered.empty:
    st.warning("No books found. Please change your filters.")
    st.stop()

# --------------------------------------------------
# KPI CARDS
# --------------------------------------------------

st.markdown("## 📊 Dashboard Overview")

c1, c2, c3, c4 = st.columns(4)

c1.metric("Book Entries", f"{len(filtered):,}")
c2.metric("Unique Books", f"{filtered['Name'].nunique():,}")
c3.metric("Average Rating", f"{filtered['User Rating'].mean():.2f} ⭐")
c4.metric("Average Price", f"${filtered['Price'].mean():.2f}")

st.divider()

# --------------------------------------------------
# YEARLY TREND
# --------------------------------------------------

st.markdown("## 📈 Bestseller Trends")

left, right = st.columns(2)

with left:
    yearly = (
        filtered.groupby("Year")
        .size()
        .reset_index(name="Entries")
    )

    fig = px.line(
        yearly,
        x="Year",
        y="Entries",
        markers=True,
        template="plotly_dark",
        title="Bestseller Entries by Year"
    )

    fig.update_traces(line=dict(width=3))
    st.plotly_chart(fig, use_container_width=True)

with right:
    genre_data = (
        filtered["Genre"]
        .value_counts()
        .reset_index()
    )

    genre_data.columns = ["Genre", "Entries"]

    fig = px.pie(
        genre_data,
        names="Genre",
        values="Entries",
        hole=0.5,
        template="plotly_dark",
        title="Fiction vs Non-Fiction"
    )

    st.plotly_chart(fig, use_container_width=True)

# --------------------------------------------------
# RATINGS AND PRICE ANALYSIS
# --------------------------------------------------

st.markdown("## ⭐ Ratings & Price Analysis")

left, right = st.columns(2)

with left:
    rating_data = (
        filtered.groupby("Genre")["User Rating"]
        .mean()
        .reset_index()
    )

    fig = px.bar(
        rating_data,
        x="Genre",
        y="User Rating",
        color="Genre",
        template="plotly_dark",
        title="Average Rating by Genre"
    )

    fig.update_layout(showlegend=False)
    st.plotly_chart(fig, use_container_width=True)

with right:
    fig = px.histogram(
        filtered,
        x="Price",
        color="Genre",
        nbins=25,
        template="plotly_dark",
        title="Book Price Distribution"
    )

    st.plotly_chart(fig, use_container_width=True)

# --------------------------------------------------
# TOP 10 AUTHORS
# --------------------------------------------------

st.markdown("## ✍️ Top 10 Authors")

top_authors = (
    filtered["Author"]
    .value_counts()
    .head(10)
    .reset_index()
)

top_authors.columns = ["Author", "Bestseller Entries"]

fig = px.bar(
    top_authors,
    x="Bestseller Entries",
    y="Author",
    orientation="h",
    color="Bestseller Entries",
    template="plotly_dark",
    title="Authors with Most Bestseller Entries"
)

fig.update_layout(
    yaxis={"categoryorder": "total ascending"}
)

st.plotly_chart(fig, use_container_width=True)

# --------------------------------------------------
# TOP 10 MOST REVIEWED BOOKS
# --------------------------------------------------

st.markdown("## 📚 Top 10 Most-Reviewed Books")

top_books = (
    filtered.sort_values("Reviews", ascending=False)
    .drop_duplicates(subset=["Name", "Author"])
    .head(10)
)

fig = px.bar(
    top_books.sort_values("Reviews"),
    x="Reviews",
    y="Name",
    orientation="h",
    color="Genre",
    hover_data=["Author", "User Rating", "Price"],
    template="plotly_dark",
    title="Books Ranked by Number of Reviews"
)

st.plotly_chart(fig, use_container_width=True)

# --------------------------------------------------
# HIGHEST RATED BOOKS
# --------------------------------------------------

st.markdown("## 🏆 Highest-Rated Books")

min_reviews = st.slider(
    "Minimum number of reviews for this ranking",
    min_value=0,
    max_value=int(df["Reviews"].max()),
    value=min(1000, int(df["Reviews"].max())),
    step=100
)

highest_rated = (
    filtered[filtered["Reviews"] >= min_reviews]
    .sort_values(
        ["User Rating", "Reviews"],
        ascending=[False, False]
    )
    .drop_duplicates(subset=["Name", "Author"])
    .head(10)
)

if not highest_rated.empty:
    st.dataframe(
        highest_rated[
            ["Name", "Author", "User Rating", "Reviews", "Price", "Genre"]
        ],
        use_container_width=True,
        hide_index=True
    )
else:
    st.info("No books meet this review threshold. Try lowering it.")

# --------------------------------------------------
# RATINGS VS REVIEWS
# --------------------------------------------------

st.markdown("## 🔍 Ratings vs Reviews")

fig = px.scatter(
    filtered,
    x="Reviews",
    y="User Rating",
    color="Genre",
    hover_name="Name",
    hover_data=["Author", "Price", "Year"],
    template="plotly_dark",
    opacity=0.7,
    title="Relationship Between Ratings and Reviews"
)

st.plotly_chart(fig, use_container_width=True)

# --------------------------------------------------
# COMPLETE DATASET
# --------------------------------------------------

st.markdown("## 📖 Explore All Books")

search = st.text_input(
    "Search by book title or author"
)

table_data = filtered.copy()

if search:
    table_data = table_data[
        table_data["Name"].str.contains(
            search, case=False, na=False
        )
        | table_data["Author"].str.contains(
            search, case=False, na=False
        )
    ]

st.dataframe(
    table_data.sort_values("Reviews", ascending=False),
    use_container_width=True,
    hide_index=True
)

# --------------------------------------------------
# DOWNLOAD
# --------------------------------------------------

csv = filtered.to_csv(index=False).encode("utf-8")

st.download_button(
    label="⬇️ Download Filtered Dataset",
    data=csv,
    file_name="amazon_books_filtered.csv",
    mime="text/csv"
)

# --------------------------------------------------
# ABOUT PROJECT
# --------------------------------------------------

st.divider()

st.markdown("## 💡 About This Project")

st.write("""
This project analyzes Amazon's Top 50 Bestselling Books dataset
from 2009 to 2019 using Python.

**Technologies:** Python, Pandas, Streamlit, Plotly

**Analysis includes:**
- Bestseller entries and yearly trends
- Fiction and Non-Fiction comparisons
- Author appearances
- Book ratings and review counts
- Book price distribution
- Interactive data exploration
""")

st.caption(
    "Data source: Kaggle — Amazon Top 50 Bestselling Books (2009–2019). "
    "Bestseller entries and review counts are not actual sales figures."
)
