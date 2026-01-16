import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns


# Load dataset
df = pd.read_csv("dataset/netflix_titles.csv")

# Initial check
print(df.head())
print(df.shape)
print(df.columns)

# Missing values
print("\nMissing values per column:\n")
print(df.isnull().sum())

# Data cleaning
df['director'].fillna('Unknown', inplace=True)
df['cast'].fillna('Unknown', inplace=True)
df['country'].fillna('Unknown', inplace=True)
df['rating'].fillna('Not Rated', inplace=True)
df.dropna(subset=['date_added', 'duration'], inplace=True)
df.drop_duplicates(inplace=True)

# Verify cleaning
print("\nAfter cleaning:\n")
print(df.isnull().sum())
print("Final dataset shape:", df.shape)

# =====================
# EDA VISUALIZATIONS
# =====================

# Movies vs TV Shows
df['type'].value_counts().plot(kind='bar')
plt.title("Movies vs TV Shows on Netflix")
plt.xlabel("Type")
plt.ylabel("Count")
plt.show()

# Content growth over years
df['release_year'].value_counts().sort_index().plot(figsize=(10,5))
plt.title("Netflix Content Growth Over Years")
plt.xlabel("Year")
plt.ylabel("Number of Titles")
plt.show()

# Ratings distribution
plt.figure(figsize=(12,5))
sns.countplot(data=df, x='rating', hue='type')
plt.xticks(rotation=45)
plt.title("Ratings Distribution by Content Type")
plt.show()

# Top 10 countries
df['country'].value_counts().head(10).plot(kind='bar')
plt.title("Top 10 Content Producing Countries")
plt.xlabel("Country")
plt.ylabel("Count")
plt.show()

import sqlite3
# =====================
# SQL ANALYSIS (SQLite)
# =====================

# Create SQLite database
conn = sqlite3.connect("netflix.db")

# Store DataFrame as SQL table
df.to_sql("netflix_titles", conn, if_exists="replace", index=False)

print("\nData successfully loaded into SQLite database.")
query1 = """
SELECT type, COUNT(*) AS total_count
FROM netflix_titles
GROUP BY type;
"""

result1 = pd.read_sql(query1, conn)
print("\nMovies vs TV Shows (SQL):\n", result1)
query2 = """
SELECT release_year, COUNT(*) AS total_titles
FROM netflix_titles
GROUP BY release_year
ORDER BY release_year;
"""

result2 = pd.read_sql(query2, conn)
print("\nContent growth by year (SQL):\n", result2.tail())

query3 = """
SELECT country, COUNT(*) AS total_titles
FROM netflix_titles
WHERE country != 'Unknown'
GROUP BY country
ORDER BY total_titles DESC
LIMIT 10;
"""

result3 = pd.read_sql(query3, conn)
print("\nTop 10 content producing countries (SQL):\n", result3)

query4 = """
SELECT rating, COUNT(*) AS total_titles
FROM netflix_titles
GROUP BY rating
ORDER BY total_titles DESC;
"""

result4 = pd.read_sql(query4, conn)
print("\nRatings distribution (SQL):\n", result4)

conn.close()

result1.to_csv("movies_vs_tvshows_sql.csv", index=False)
result3.to_csv("top_countries_sql.csv", index=False)
