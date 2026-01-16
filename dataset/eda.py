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
