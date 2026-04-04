import streamlit as st
import pandas as pd

st.set_page_config(
    page_title="Movie Recommendation System",
    page_icon="🌸",
    layout="wide"
)

st.markdown(
    """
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

    .stButton>button {
        background-color: #ff66b2;
        color: white;
        border-radius: 15px;
        border: none;
        padding: 10px 20px;
        font-size: 16px;
    }

    .stNumberInput label {
        color: #880e4f;
        font-weight: bold;
    }

    .cute-box {
        background-color: #fff0f5;
        padding: 15px;
        border-radius: 15px;
        border: 2px solid #ffb6c1;
        margin-bottom: 20px;
        text-align: center;
        font-size: 18px;
        color: #c2185b;
    }
    </style>
    """,
    unsafe_allow_html=True
)

st.title("🌸🎬 Movie Recommendation System 💖✨")
st.image(
    "https://images.unsplash.com/photo-1489599849927-2ee91cede3ba",
    use_container_width=True
)
st.markdown("<div class='cute-box'>🌷 Find movies based on your mood and taste 🌷</div>", unsafe_allow_html=True)

movies = pd.read_csv('movies.csv')
ratings = pd.read_csv('ratings.csv')

movie_data = pd.merge(ratings, movies, on='movieId')

st.subheader("🌼 Select User")

user_id = st.number_input(
    "💕 Enter User ID",
    min_value=1,
    max_value=610,
    value=1
)

user_data = movie_data[movie_data['userId'] == user_id]

st.subheader("🌸 User Data")
st.write(user_data.head())

st.subheader("🎀 Movies Data")
st.write(movies.head())

st.subheader("💜 Ratings Data")
st.write(ratings.head())

st.subheader("🌷 Merged Movie Data")
st.write(movie_data.head())

st.markdown("---")
st.markdown("### 💖✨ Thank you for using this cute movie recommender 🌸🎬")
st.subheader("🌈 Select Mood")

mood = st.selectbox(
    "✨ Choose Your Mood",
    ["Happy", "Sad", "Excited", "Relaxed"]
)

st.write("💖 Selected Mood:", mood)
if mood == "Happy":
    mood_genres = ['Comedy', 'Animation']
elif mood == "Sad":
    mood_genres = ['Drama', 'Romance']
elif mood == "Excited":
    mood_genres = ['Action', 'Adventure', 'Thriller']
elif mood == "Relaxed":
    mood_genres = ['Comedy', 'Fantasy']
else:
    mood_genres = []

st.write("🌸 Recommended Genres for Your Mood:", mood_genres)
mood_recommendations = movie_data[
    movie_data['genres'].str.contains('|'.join(mood_genres), case=False, na=False)
]

mood_recommendations = mood_recommendations[['title', 'genres']].drop_duplicates()

st.subheader("🎬 Mood Based Recommendations")

st.write(mood_recommendations.head(10))

st.subheader("💌 Why These Movies?")

for index, row in mood_recommendations.head(5).iterrows():
    st.markdown(f"""
    🌸 **{row['title']}**  
    🎭 Genre: {row['genres']}  
    💖 Reason: Recommended because your current mood is **{mood}**  
    """)
    favorite_movies = user_data[user_data['rating'] >= 4]

genre_list = []

for genres in favorite_movies['genres']:
    split_genres = genres.split('|')
    genre_list.extend(split_genres)

from collections import Counter

genre_count = Counter(genre_list)

genre_df = pd.DataFrame(genre_count.items(), columns=['Genre', 'Count'])

genre_df = genre_df.sort_values(by='Count', ascending=False)

top_genre_count = genre_df['Count'].iloc[0]
total_genre_count = genre_df['Count'].sum()

bubble_score = top_genre_count / total_genre_count

if bubble_score >= 0.7:
    bubble_status = "High Filter Bubble"
elif bubble_score >= 0.4:
    bubble_status = "Medium Filter Bubble"
else:
    bubble_status = "Low Filter Bubble"

st.subheader("🫧 Filter Bubble Score")
st.write("Bubble Score:", round(bubble_score, 2))
st.write("Bubble Status:", bubble_status)
col1, col2, col3 = st.columns(3)

with col1:
    st.markdown("""
    <div style="
        background-color:#fff0f5;
        padding:20px;
        border-radius:20px;
        text-align:center;
        border:2px solid #ffb6c1;
    ">
        <h3 style="color:#d63384;">🎬 Smart Recommendations</h3>
        <p style="color:#880e4f;">Get movies based on your taste and favorite genres</p>
    </div>
    """, unsafe_allow_html=True)

with col2:
    st.markdown("""
    <div style="
        background-color:#fff0f5;
        padding:20px;
        border-radius:20px;
        text-align:center;
        border:2px solid #ffb6c1;
    ">
        <h3 style="color:#d63384;">💖 Mood Based Movies</h3>
        <p style="color:#880e4f;">Choose your mood and get perfect movie suggestions</p>
    </div>
    """, unsafe_allow_html=True)

with col3:
    st.markdown("""
    <div style="
        background-color:#fff0f5;
        padding:20px;
        border-radius:20px;
        text-align:center;
        border:2px solid #ffb6c1;
    ">
        <h3 style="color:#d63384;">🫧 Bubble Score</h3>
        <p style="color:#880e4f;">See whether you are stuck in one genre or explore many</p>
    </div>
    """, unsafe_allow_html=True)
    st.sidebar.markdown("## 🌸 Navigation Menu")

st.sidebar.info("""
💖 Go to different pages from sidebar:

- Home
- Graphs
- Recommendations
- Bubble Score
""")

st.sidebar.markdown("### 🎀 Project Features")
st.sidebar.write("✔ Mood Based Recommendations")
st.sidebar.write("✔ Favorite Genre Graph")
st.sidebar.write("✔ Bubble Score Analysis")
st.sidebar.write("✔ Personalized Movie Suggestions")
