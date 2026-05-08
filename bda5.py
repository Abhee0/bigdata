import pandas as pd
import io
import requests

# --- Step 1: Load MovieLens Dataset ---

url = "https://files.grouplens.org/datasets/movielens/ml-100k/u.data"

print("Fetching movie rating data...")

# Download dataset

response = requests.get(url)

# Read dataset into DataFrame

df = pd.read_csv(
    io.StringIO(response.text),
    sep='\t',
    names=['user_id', 'movie_id', 'rating', 'timestamp']
)

# --- Step 2: Mapper Function ---

def mapper(data):

    mapped_values = []

    for index, row in data.iterrows():

        # Emit movie_id and rating

        mapped_values.append((row['movie_id'], row['rating']))

    return mapped_values

# --- Step 3: Reducer Function ---

def reducer(mapped_values):

    movie_ratings_sum = {}

    movie_counts = {}

    for movie_id, rating in mapped_values:

        # Initialize dictionary entries

        if movie_id not in movie_ratings_sum:

            movie_ratings_sum[movie_id] = 0

            movie_counts[movie_id] = 0

        # Add rating

        movie_ratings_sum[movie_id] += rating

        # Increase count

        movie_counts[movie_id] += 1

    # Calculate average ratings

    averages = {
        movie_id: movie_ratings_sum[movie_id] / movie_counts[movie_id]
        for movie_id in movie_ratings_sum
    }

    return averages

# --- Step 4: Execute MapReduce ---

print("Mapping data...")

mapped_data = mapper(df)

print("Reducing data...")

average_ratings = reducer(mapped_data)

# --- Step 5: Convert to DataFrame ---

result_df = pd.DataFrame(
    list(average_ratings.items()),
    columns=['Movie ID', 'Average Rating']
)

# --- Step 6: Display Output ---

print("\n--- Average Ratings (First 10 Movies) ---")

print(result_df.head(10).to_string(index=False))