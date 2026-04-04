import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
from collections import Counter

st.set_page_config(page_title="Graphs", page_icon="🌸", layout="wide")

st.title("🌸 Favorite Genre Graph Page 💖")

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

fig, ax = plt.subplots(figsize=(8, 4))

bar_colors = ['#ff66b2', '#ff99cc', '#ffb6c1', '#ff85a2', '#ffc0cb']

ax.bar(
    genre_df['Genre'],
    genre_df['Count'],
    color=bar_colors[:len(genre_df)]
)

ax.set_xlabel("Genre", color='#c2185b')
ax.set_ylabel("Count", color='#c2185b')
ax.set_title("💖 User Favorite Genres 🌸", color='#d63384', fontsize=14)

plt.xticks(rotation=45, color='#880e4f')
plt.yticks(color='#880e4f')

st.pyplot(fig)