import streamlit as st
import pandas as pd
from collections import Counter

st.set_page_config(
    page_title="Bubble Score",
    page_icon="🫧",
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
}

.score-box {
    background-color: #fff0f5;
    padding: 20px;
    border-radius: 20px;
    border: 2px solid #ffb6c1;
    text-align: center;
    margin-top: 20px;
}
</style>
""", unsafe_allow_html=True)

st.title("🫧 Filter Bubble Score Page 💖")

movies = pd.read_csv('movies.csv')
ratings = pd.read_csv('ratings.csv')

movie_data = pd.merge(ratings, movies, on='movieId')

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

top_genre_count = genre_df['Count'].iloc[0]
total_genre_count = genre_df['Count'].sum()

bubble_score = top_genre_count / total_genre_count

if bubble_score >= 0.7:
    bubble_status = "High Filter Bubble 🚨"
elif bubble_score >= 0.4:
    bubble_status = "Medium Filter Bubble 🌸"
else:
    bubble_status = "Low Filter Bubble 💖"

st.markdown(f"""
<div class="score-box">
    <h2>🫧 Bubble Scre: {round(bubble_score
, 2)}</h2>
    <h2>{bubble_status}</h2>
</div>
""", unsafe_allow_html=True)