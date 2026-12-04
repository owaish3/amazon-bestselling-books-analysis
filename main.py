
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
import os

# Project setup
os.makedirs("visualizations", exist_ok=True)

sns.set_theme(style="whitegrid")

# Load dataset
df = pd.read_csv("dataset/amazon_books.csv")

print("\n--- Dataset Overview ---")
print(df.head())
print(df.info())
print(df.describe(include="all"))

# Data cleaning
df.drop_duplicates(inplace=True)
df.dropna(subset=["Name", "Author"], inplace=True)

# Convert numerical columns
for col in ["User Rating", "Reviews", "Price", "Year"]:
    df[col] = pd.to_numeric(df[col], errors="coerce")

df.dropna(subset=["User Rating", "Reviews", "Price", "Year"], inplace=True)

# Feature engineering
df["Year"] = df["Year"].astype(int)

# 1. Top 10 bestselling books
top_books = df.sort_values(
    by="Reviews", ascending=False
).head(10)

plt.figure(figsize=(12, 6))
sns.barplot(data=top_books, x="Reviews", y="Name")
plt.title("Top 10 Books by Number of Reviews")
plt.tight_layout()
plt.savefig("visualizations/top_books.png")
plt.close()

# 2. Top 10 authors
top_authors = df["Author"].value_counts().head(10)

plt.figure(figsize=(12, 6))
sns.barplot(x=top_authors.values, y=top_authors.index)
plt.title("Top 10 Most Popular Authors")
plt.xlabel("Number of Bestseller Entries")
plt.tight_layout()
plt.savefig("visualizations/top_authors.png")
plt.close()

# 3. Genre distribution
plt.figure(figsize=(8, 6))
df["Genre"].value_counts().plot.pie(
    autopct="%1.1f%%",
    startangle=90
)
plt.title("Book Genre Distribution")
plt.ylabel("")
plt.tight_layout()
plt.savefig("visualizations/genre_distribution.png")
plt.close()

# 4. Average ratings by genre
genre_ratings = df.groupby("Genre")["User Rating"].mean()

plt.figure(figsize=(8, 5))
sns.barplot(x=genre_ratings.index, y=genre_ratings.values)
plt.title("Average Ratings by Genre")
plt.ylabel("Average Rating")
plt.tight_layout()
plt.savefig("visualizations/genre_ratings.png")
plt.close()

# 5. Yearly trends
yearly_trends = df.groupby("Year").size()

plt.figure(figsize=(12, 5))
sns.lineplot(x=yearly_trends.index, y=yearly_trends.values,
             marker="o")
plt.title("Yearly Bestseller Trends")
plt.xlabel("Year")
plt.ylabel("Number of Bestseller Entries")
plt.tight_layout()
plt.savefig("visualizations/yearly_trends.png")
plt.close()

# 6. Price distribution
plt.figure(figsize=(8, 5))
sns.histplot(df["Price"], bins=20, kde=True)
plt.title("Book Price Distribution")
plt.xlabel("Price")
plt.tight_layout()
plt.savefig("visualizations/price_distribution.png")
plt.close()

# 7. Rating vs Reviews
plt.figure(figsize=(8, 5))
sns.scatterplot(
    data=df,
    x="Reviews",
    y="User Rating",
    hue="Genre"
)
plt.title("Book Ratings vs Reviews")
plt.tight_layout()
plt.savefig("visualizations/ratings_vs_reviews.png")
plt.close()

# Generate insights
print("\n--- KEY INSIGHTS ---")

print("\nTop 5 Authors:")
print(df["Author"].value_counts().head())

print("\nHighest Rated Genres:")
print(genre_ratings.sort_values(ascending=False))

print("\nAverage Book Price:", round(df["Price"].mean(), 2))
print("Average User Rating:", round(df["User Rating"].mean(), 2))

print("\nYearly Bestseller Entries:")
print(yearly_trends)

# Save cleaned dataset
df.to_csv("cleaned_amazon_books.csv", index=False)

print("\nAnalysis completed successfully!")
print("Charts saved in the visualizations folder.")
