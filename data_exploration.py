import pandas as pd

# Load cleaned dataset
df = pd.read_csv("./Netflix_shows_movies/netflix_data_cleaned.csv")

# Replace or handle NaN
df = df.replace("Unknown", pd.NA)
df = df.dropna(how="all") 
df = df.fillna("N/A")            

# Step 1: Describe dataset
print("📊 Dataset Info:")
print(df.info())

print("\n📊 Dataset Description:")
print(df.describe(include="all"))

print("\n📊 Datetime Columns Summary:")
for col in df.select_dtypes(include="datetime"):
    print(f"\n{col}:")
    print(f"Min: {df[col].min()}")
    print(f"Max: {df[col].max()}")
    print(f"Unique: {df[col].nunique()}")

# ----- Top Countries -----
country_counts = (
    df['country']
    .dropna()
    .str.split(',')
    .explode()
    .str.strip()
)
# Exclude "Unknown"
country_counts = country_counts[country_counts.str.lower() != "n/a"]
print("\nTop 10 Countries with most content:")
print(country_counts.value_counts().head(10))

# ----- Top Directors -----
director_counts = (
    df['director']
    .dropna()
    .str.split(',')
    .explode()
    .str.strip()
)
# Exclude "Unknown"
director_counts = director_counts[director_counts.str.lower() != "n/a"]
print("\nTop 10 Directors:")
print(director_counts.value_counts().head(10))

# Ratings
print("\nRatings distribution:")
print(df['rating'].value_counts())

