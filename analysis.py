# -----------------------------
# IMPORT LIBRARIES
# -----------------------------
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import os

# -----------------------------
# CREATE OUTPUT FOLDER
# -----------------------------
os.makedirs("outputs", exist_ok=True)

# -----------------------------
# LOAD DATASET
# -----------------------------
df = pd.read_csv('data/netflix_titles.csv')

# -----------------------------
# BASIC INFO
# -----------------------------
print("\nFirst 5 rows:")
print(df.head())

print("\nDataset Info:")
print(df.info())

print("\nMissing Values:")
print(df.isnull().sum())

# -----------------------------
# DATA CLEANING
# -----------------------------

# Fill missing values
df['director'] = df['director'].fillna('Unknown')
df['cast'] = df['cast'].fillna('Unknown')
df['country'] = df['country'].fillna('Unknown')
df['rating'] = df['rating'].fillna('Not Rated')
df['duration'] = df['duration'].fillna('Unknown')

# Fix date issue (IMPORTANT)
df['date_added'] = df['date_added'].str.strip()
df['date_added'] = pd.to_datetime(df['date_added'], errors='coerce')

# Drop null dates
df = df.dropna(subset=['date_added'])

# Remove duplicates
df = df.drop_duplicates()

# Extract features
df['year_added'] = df['date_added'].dt.year
df['month_added'] = df['date_added'].dt.month

print("\nCleaned Data Info:")
print(df.info())

# -----------------------------
# VISUALIZATION (SAVE OUTPUTS)
# -----------------------------

sns.set()

# 1. Movies vs TV Shows
plt.figure()
sns.countplot(x='type', data=df)
plt.title("Movies vs TV Shows")
plt.savefig("outputs/movies_vs_tvshows.png")
plt.close()

# 2. Content added over years
plt.figure()
df['year_added'].value_counts().sort_index().plot(kind='line')
plt.title("Content Added Over Years")
plt.xlabel("Year")
plt.ylabel("Count")
plt.savefig("outputs/content_over_years.png")
plt.close()

# 3. Top 10 Countries
plt.figure()
df['country'].value_counts().head(10).plot(kind='bar')
plt.title("Top 10 Countries")
plt.xlabel("Country")
plt.ylabel("Count")
plt.savefig("outputs/top_countries.png")
plt.close()

# 4. Ratings Distribution
plt.figure()
sns.countplot(y='rating', data=df, order=df['rating'].value_counts().index)
plt.title("Ratings Distribution")
plt.savefig("outputs/ratings_distribution.png")
plt.close()

# 5. Top Genres
plt.figure()
genres = df['listed_in'].str.split(', ', expand=True).stack()
genres.value_counts().head(10).plot(kind='bar')
plt.title("Top 10 Genres")
plt.xlabel("Genre")
plt.ylabel("Count")
plt.savefig("outputs/top_genres.png")
plt.close()

# 6. Monthly Content Addition
plt.figure()
df['month_added'].value_counts().sort_index().plot(kind='bar')
plt.title("Content Added by Month")
plt.xlabel("Month")
plt.ylabel("Count")
plt.savefig("outputs/monthly_content.png")
plt.close()

# -----------------------------
# KEY INSIGHTS
# -----------------------------
print("\n🔍 KEY INSIGHTS:")

print("Total Content:", len(df))
print("Movies:", len(df[df['type'] == 'Movie']))
print("TV Shows:", len(df[df['type'] == 'TV Show']))

print("\nTop 5 Countries:")
print(df['country'].value_counts().head())

print("\nTop 5 Genres:")
print(genres.value_counts().head())

print("\n✅ All graphs saved in 'outputs/' folder!")