# 📊 Netflix Data Analysis & Visualization

This project analyzes and visualizes Netflix shows and movies dataset.
It includes **data preparation**, **cleaning**, **exploration**, and **visualization** steps implemented in **Python** and **R**.

## 📂 Project Structure
```
.
├── data_preparation.py
├── data_cleaning.py    
├── data_exploration.py 
├── data_visualization.py 
├── netflix_data.csv.zip 
├── netflix_visualization.R  
├── Netflix_shows_movies/    
│   ├── netflix_data.csv
│   ├── netflix_data_cleaned.csv
│   ├── top_10_genres.png
│   ├── movies_rating.png
│   ├── movies_rating1.png
│   ├── movies_duration.png
│   ├── movies_released_per_year.png
│   ├── titles_added_per_year.png
│   └── ...
└── README.md
```

## ⚙️ Requirements
**Python**
- Python 3.9+
- Install dependencies:
```
pip install pandas matplotlib seaborn
```
**R**
- Install required R package:
```
install.packages("ggplot2")
```

## 🚀 How to Run
**1. Data Preparation**

Extract the dataset and verify the structure.
```
python data_preparation.py
```
👉 Output: Dataset extracted to ```Netflix_shows_movies/```.

**2. Data Cleaning**

Handle missing values and standardize column names.
```
python data_cleaning.py
```
👉 Output: Cleaned dataset ```netflix_data_cleaned.csv``` saved in ```Netflix_shows_movies/```.

**3. Data Exploration**

Explore the dataset with descriptive statistics.
```
python data_exploration.py
```

This script outputs:
- Dataset info & summary
- Top 10 countries with most content
- Top 10 directors
- Ratings distribution

**4. Data Visualization (Python)**

Generate charts using **Matplotlib & Seaborn**:

```
python data_visualization.py
```
👉 Output: PNG charts in ```Netflix_shows_movies/```:
- ```top_10_genres.png```
- ```movies_rating.png```
- ```movies_rating1.png```
- ```movies_duration.png```
- ```movies_released_per_year.png```
- ```titles_added_per_year.png```

**5. Data Visualization (R)**

Example visualization using ```ggplot2```:
```
Rscript netflix_visualization.R
```
👉 Output: Ratings distribution chart in R plot window.

## 📊 Visuals Produced
- **Top 10 Genres**
- **Distribution of Ratings (Python + R)**
- **Top Durations**
- **Titles Released per Year**
- **Titles Added per Year**

## 📌 Notes
- Missing values are replaced with ```"Unknown"``` during cleaning.
- Directors/countries with multiple names are split so each counts individually.
- ```"Unknown"``` values are excluded from ranking analyses.