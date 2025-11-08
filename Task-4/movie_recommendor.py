import pandas as pd
import numpy as np
from sklearn.metrics.pairwise import cosine_similarity
from sklearn.feature_extraction.text import TfidfVectorizer

# ---------------------------------------------------
# STEP 1: Create Movie Data
# ---------------------------------------------------
movies = pd.DataFrame({
    'movie_id': [1, 2, 3, 4, 5],
    'title': ['Interstellar', 'Inception', 'The Dark Knight', 'Avatar', 'Titanic'],
    'genres': ['Sci-Fi Adventure', 'Sci-Fi Thriller', 'Action Crime', 'Sci-Fi Fantasy', 'Romance Drama']
})

ratings = pd.DataFrame({
    'user_id': [1, 1, 1, 2, 2, 3, 3, 3],
    'movie_id': [1, 2, 3, 2, 4, 1, 4, 5],
    'rating': [5, 4, 5, 3, 4, 4, 5, 3]
})

# ---------------------------------------------------
# STEP 2: Content-Based Filtering
# ---------------------------------------------------
tfidf = TfidfVectorizer(stop_words='english')
tfidf_matrix = tfidf.fit_transform(movies['genres'])
cosine_sim = cosine_similarity(tfidf_matrix, tfidf_matrix)

def recommend_content_based(title, top_n=3):
    """Recommend movies based on genre similarity."""
    if title not in movies['title'].values:
        return ["Sorry, that movie isn't in our database."]
    idx = movies[movies['title'] == title].index[0]
    sim_scores = list(enumerate(cosine_sim[idx]))
    sim_scores = sorted(sim_scores, key=lambda x: x[1], reverse=True)
    top_indices = [i[0] for i in sim_scores[1:top_n+1]]
    return movies.iloc[top_indices]['title'].tolist()

# ---------------------------------------------------
# STEP 3: Collaborative Filtering
# ---------------------------------------------------
user_item_matrix = ratings.pivot_table(index='user_id', columns='movie_id', values='rating')
user_similarity = cosine_similarity(user_item_matrix.fillna(0))
user_sim_df = pd.DataFrame(user_similarity, index=user_item_matrix.index, columns=user_item_matrix.index)

def recommend_collaborative(user_id, top_n=3):
    """Recommend movies based on similar users."""
    if user_id not in user_item_matrix.index:
        return ["Invalid user ID. Try 1, 2, or 3."]
    sim_users = user_sim_df[user_id].sort_values(ascending=False).index[1:]
    user_ratings = user_item_matrix.loc[user_id]
    recommendations = pd.Series(dtype=float)
    for u in sim_users:
        sim_score = user_sim_df[user_id][u]
        ratings_u = user_item_matrix.loc[u]
        weighted_ratings = ratings_u * sim_score
        recommendations = recommendations.add(weighted_ratings, fill_value=0)
    recommendations = recommendations.drop(user_ratings[user_ratings.notna()].index, errors='ignore')
    top_movies = recommendations.sort_values(ascending=False).head(top_n).index
    return movies[movies['movie_id'].isin(top_movies)]['title'].tolist()

# ---------------------------------------------------
# STEP 4: Hybrid System
# ---------------------------------------------------
def hybrid_recommendation(user_id, liked_movie):
    cb_recs = recommend_content_based(liked_movie, top_n=3)
    cf_recs = recommend_collaborative(user_id, top_n=3)
    combined = cb_recs + cf_recs
    final_recs = pd.Series(combined).value_counts().index.tolist()
    return final_recs[:3]

# ---------------------------------------------------
# STEP 5: Interactive AI Input
# ---------------------------------------------------
if __name__ == "__main__":
    print("🎬 Welcome to Movie Recommender AI!")
    print("Available movies:", ', '.join(movies['title'].values))
    print("Available users: 1, 2, 3")
    print("-" * 60)

    while True:
        user_id = input("Enter user ID (1-3) or 'q' to quit: ")
        if user_id.lower() == 'q':
            print("👋 Exiting Movie Recommender. Goodbye!")
            break

        if not user_id.isdigit():
            print("❌ Please enter a valid number (1-3).")
            continue

        user_id = int(user_id)
        liked_movie = input("Enter a movie you liked: ").strip()

        print("\n💡 Recommended for you:")
        recommendations = hybrid_recommendation(user_id, liked_movie)
        for i, movie in enumerate(recommendations, 1):
            print(f"{i}. {movie}")
        print("-" * 60)
