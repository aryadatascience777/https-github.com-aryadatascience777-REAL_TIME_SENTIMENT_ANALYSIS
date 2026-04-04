import streamlit as st
import pandas as pd
from collections import Counter

st.set_page_config(
    page_title="Recommendations",
    page_icon="💖",
    layout="wide"
)

st.markdown("""
<style>
.stApp {
    background: linear-gradient(to right, #ffe6f0, #fff0f5);
}

h1 {
    color: #d63384;
    text-align: center;
    font-family: Arial;
}

h2, h3 {
    color: #c2185b;
}

.stNumberInput label {
    color: #880e4f;
    font-weight: bold;
}

.recommend-box {
    background-color: #fff0f5;
    padding: 15px;
    border-radius: 15px;
    margin-bottom: 15px;
    border: 2px solid #ffb6c1;
}
</style>
""", unsafe_allow_html=True)

st.title("💖 Movie Recommendations Page 🌸")
st.markdown("### 🎬 Find movies based on your favorite genres ✨")

movies = pd.read_csv('movies.csv')
ratings = pd.read_csv('ratings.csv')

movie_data = pd.merge(ratings, movies, on='movieId')

st.subheader("🌷 Select User")

user_id = st.number_input(
    "💕 Enter User ID",
    min_value=1,
    max_value=610,
    value=1
)

user_data = movie_data[movie_data['userId'] == user_id]

favorite_movies = user_data[user_data['rating'] >= 4]

genre_list = []

for genres in favorite_movies['genres']:
    split_genres = genres.split('|')
    genre_list.extend(split_genres)

genre_count = Counter(genre_list)

genre_df = pd.DataFrame(genre_count.items(), columns=['Genre', 'Count'])
genre_df = genre_df.sort_values(by='Count', ascending=False)

top_genres = genre_df['Genre'].head(3).tolist()

st.subheader("🌸 Top Favorite Genres")
st.write(top_genres)

recommended_movies = movie_data[
    movie_data['genres'].str.contains('|'.join(top_genres), case=False, na=False)
]

recommended_movies = recommended_movies[['title', 'genres']].drop_duplicates()

watched_movies = user_data['title'].unique()

final_recommendations = recommended_movies[
    ~recommended_movies['title'].isin(watched_movies)
]

st.subheader("💖 Recommended Movies For You")

for index, row in final_recommendations.head(10).iterrows():
    st.markdown(f"""
    <div class="recommend-box">
        <h4 style="color:#d63384;">🎬 {row['title']}</h4>
        <p style="color:#c2185b;"><b>🎭 Genre:</b> {row['genres']}</p>
        <p style="color:#880e4f;">💖 Recommended because you like {', '.join(top_genres)}</p>
    </div>
    """, unsafe_allow_html=True)

st.title("Movie Recommender")
st.markdown("### 🌷 Enjoy Your Personalized Movie Suggestions 💕")
st.subheader("💡 Explainable Recommendations")

for index, row in final_recommendations.head(5).iterrows():
    
    movie_genres = row['genres']
    
    matched_genres = []
    
    for genre in top_genres:
        if genre in movie_genres:
            matched_genres.append(genre)
    
    st.markdown(f"""
    <div style="
        background-color:#fff0f5;
        padding:15px;
        border-radius:15px;
        margin-bottom:15px;
        border:2px solid #ffb6c1;
    ">
        <h4 style="color:#d63384;">🎬 {row['title']}</h4>
        <p style="color:#c2185b;"><b>🎭 Genre:</b> {row['genres']}</p>
        <p style="color:#880e4f;">
        💖 Recommended because you like: {', '.join(matched_genres)}
        </p>
    </div>
    """, unsafe_allow_html=True)