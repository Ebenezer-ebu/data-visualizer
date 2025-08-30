import pandas as pd

# Load dataset
df = pd.read_csv("./Netflix_shows_movies/netflix_data.csv")

# Step 1: Handle missing values
df.fillna("Unknown", inplace=True)

# Step 2: Standardize column names (optional)
df.columns = df.columns.str.strip().str.lower().str.replace(" ", "_")

# Save cleaned file
df.to_csv("./Netflix_shows_movies/netflix_data_cleaned.csv", index=False)

print("✅ Data cleaning complete. File saved as Netflix_shows_movies_cleaned.csv")
