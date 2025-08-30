# 1. Setup
import os, zipfile, glob
import pandas as pd

zip_path = "netflix_data.csv.zip"
target_dir = "Netflix_shows_movies"
os.makedirs(target_dir, exist_ok=True)

with zipfile.ZipFile(zip_path, 'r') as z:
    z.extractall(target_dir)

csv_candidates = glob.glob(os.path.join(target_dir, "**/*.csv"), recursive=True)
if not csv_candidates:
    raise FileNotFoundError("No CSV found inside the ZIP. Check archive contents.")
csv_path = csv_candidates[0]

df = pd.read_csv(csv_path)

print("Rows x Cols:", df.shape)
print("Columns:", df.columns.tolist())

print("✅ Data preparation complete. File saved into Netflix_shows_movies")
