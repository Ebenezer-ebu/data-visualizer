import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import os

# Load dataset
df = pd.read_csv("./Netflix_shows_movies/netflix_data_cleaned.csv")
target_dir = "Netflix_shows_movies"

# Visualization 1: Most watched genres
plt.figure(figsize=(10,6))
df['listed_in'].str.split(',').explode().value_counts().head(10).plot(kind='bar')
plt.title("Top 10 Genres on Netflix")
plt.xlabel("Genres")
plt.ylabel("Count")
plt.xticks(rotation=45)
plt.tight_layout()
plt.savefig(os.path.join(target_dir, "top_10_genres.png"), dpi=150)
# plt.show()

# Visualization 2: Ratings distribution
filtered_df = df[df['rating'] != "Unknown"]

plt.figure(figsize=(8,6))
sns.countplot(
    data=filtered_df, 
    y='rating', 
    order=filtered_df['rating'].value_counts().index
)
plt.title("Distribution of Ratings")
plt.xlabel("Count")
plt.ylabel("Rating")
plt.tight_layout()
plt.savefig(os.path.join(target_dir, "movies_rating.png"), dpi=150)
# plt.show()

# --------------------------
# Visualization 2B: Rating
# --------------------------
plt.figure(figsize=(8,5))
sns.countplot(data=filtered_df, x="rating", order=filtered_df["rating"].value_counts().index)
plt.title("Distribution of Ratings on Netflix")
plt.xlabel("Rating")
plt.ylabel("Count")
plt.xticks(rotation=45)
plt.savefig(os.path.join(target_dir, "movies_rating1.png"), dpi=150)
# plt.show()

# --------------------------
# Visualization 1: Duration
# --------------------------
plt.figure(figsize=(8,5))
sns.countplot(data=df, y="duration", order=df["duration"].value_counts().index[:15])  # Top 15 durations
plt.title("Top Durations of Netflix Titles")
plt.xlabel("Count")
plt.ylabel("Duration")
plt.savefig(os.path.join(target_dir, "movies_duration.png"), dpi=150)
# plt.show()


# --------------------------
# Visualization 3: Release Year
# --------------------------
plt.figure(figsize=(10,6))
sns.histplot(data=df, x="release_year", bins=30, kde=False)
plt.title("Number of Titles Released per Year on Netflix")
plt.xlabel("Release Year")
plt.ylabel("Count")
plt.savefig(os.path.join(target_dir, "movies_released_per_year.png"), dpi=150)
# plt.show()


# Convert to datetime first
df["date_added"] = pd.to_datetime(df["date_added"], errors="coerce")

# Now extract the year
year_added = df["date_added"].dt.year.dropna().astype(int).value_counts().sort_index()

plt.figure()
year_added.plot(kind="bar")
plt.title("Titles Added per Year")
plt.xlabel("Year")
plt.ylabel("Count")
plt.tight_layout()
plt.savefig(os.path.join(target_dir, "titles_added_per_year.png"), dpi=150)
plt.close()

