# Load necessary libraries
library(ggplot2)

# Load dataset
df <- read.csv("./Netflix_shows_movies/netflix_data_cleaned.csv")

# Remove "Unknown" ratings
df_filtered <- subset(df, rating != "Unknown")

# Visualization in R: Ratings distribution
ggplot(df_filtered, aes(x = rating)) +
  geom_bar(fill="steelblue") +
  labs(title = "Ratings Distribution on Netflix",
       x = "Rating", y = "Count") +
  theme(axis.text.x = element_text(angle=45, hjust=1))
