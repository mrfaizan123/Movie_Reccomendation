import pickle
import streamlit as st
import pandas as pd
import requests
from streamlit_lottie import st_lottie
from dotenv import load_dotenv
import os

# -------------------- ENV CONFIG --------------------
load_dotenv()
TMDB_API_KEY = os.getenv("TMDB_API_KEY")

# -------------------- PAGE CONFIG --------------------
st.set_page_config(
    page_title="🎬 MovieMagic Recommender",
    page_icon="🍿",
    layout="wide",
)

# -------------------- CUSTOM CSS --------------------
st.markdown("""
<style>
/* --- Global Styles --- */
body {
  font-family: 'Poppins', sans-serif;
  background-color: #0f0f0f;
  color: #fff;
  margin: 0;
  padding: 0;
  text-align: center;
  overflow-x: hidden;
}

.container {
  padding: 20px;
}

h1 {
  color: #ff3d3d;
  font-size: 2.4rem;
  margin-bottom: 25px;
  letter-spacing: 1px;
  text-transform: uppercase;
}

/* --- Movie Grid Layout --- */
.movie-container {
  display: grid;
  grid-template-columns: repeat(auto-fit, minmax(220px, 1fr));
  gap: 25px;
  padding: 10px;
  justify-content: center;
}

/* --- Movie Card --- */
.movie-card {
  background: linear-gradient(160deg, #1a1a1a, #111);
  border-radius: 15px;
  overflow: hidden;
  transition: all 0.4s ease;
  position: relative;
  box-shadow: 0 5px 15px rgba(255, 61, 61, 0.1);
  cursor: pointer;
  animation: fadeIn 0.6s ease-in-out;
}

.movie-card:hover {
  transform: translateY(-10px) scale(1.04);
  box-shadow: 0 15px 30px rgba(255, 61, 61, 0.25);
}

/* --- Movie Image --- */
.movie-card img {
  width: 100%;
  height: 320px;
  object-fit: cover;
  border-bottom: 2px solid #ff3d3d;
  transition: all 0.4s ease;
}

.movie-card:hover img {
  transform: scale(1.08);
  filter: brightness(1.15);
}

/* --- Movie Info --- */
.movie-title {
  padding: 15px 18px 20px;
  text-align: justify;
  color: #fff;
  font-weight: 600;
  font-size: 1.05rem;
  line-height: 1.4;
  min-height: 60px;
}

.movie-card p {
  color: #cfcfcf;
  font-size: 0.9rem;
  margin: 0;
  line-height: 1.5;
  text-align: justify;
}

/* --- Hover Label --- */
.movie-card::before {
  content: "🎬 Recommended";
  position: absolute;
  top: 10px;
  left: 10px;
  background: #ff3d3d;
  color: #fff;
  padding: 5px 10px;
  border-radius: 8px;
  font-size: 0.75rem;
  font-weight: 600;
  opacity: 0;
  transform: translateY(-10px);
  transition: all 0.3s ease;
}

.movie-card:hover::before {
  opacity: 1;
  transform: translateY(0);
}

/* --- Animation --- */
@keyframes fadeIn {
  from { opacity: 0; transform: translateY(20px); }
  to { opacity: 1; transform: translateY(0); }
}

/* --- Responsive --- */
@media (max-width: 1024px) {
  h1 { font-size: 2rem; }
  .movie-card img { height: 300px; }
}

@media (max-width: 768px) {
  .movie-card img { height: 250px; }
  .movie-title { font-size: 0.95rem; }
}

@media (max-width: 480px) {
  h1 { font-size: 1.6rem; }
  .movie-card img { height: 220px; }
}
</style>
""", unsafe_allow_html=True)

# -------------------- LOAD LOTTIE --------------------
def load_lottie_url(url):
    try:
        r = requests.get(url)
        if r.status_code != 200:
            return None
        return r.json()
    except:
        return None

lottie_movie = load_lottie_url("https://assets9.lottiefiles.com/packages/lf20_ktwnwv5m.json")

# -------------------- FETCH POSTER --------------------
def fetch_poster(movie_id):
    if not TMDB_API_KEY:
        st.error("⚠️ TMDB API key missing! Add it in your .env file.")
        return "https://via.placeholder.com/500x750/cccccc/000000?text=No+API+Key"
    try:
        url = f"https://api.themoviedb.org/3/movie/{movie_id}?api_key={TMDB_API_KEY}&language=en-US"
        response = requests.get(url, timeout=5)
        response.raise_for_status()
        data = response.json()
        poster_path = data.get('poster_path')
        if poster_path:
            return "https://image.tmdb.org/t/p/w500/" + poster_path
    except:
        pass
    return "https://via.placeholder.com/500x750/cccccc/000000?text=No+Image"

# -------------------- LOAD DATA --------------------
@st.cache_data
def load_data():
    movies = pickle.load(open('movie_list.pkl', 'rb'))
    similarity = pickle.load(open('similarity1.pkl', 'rb'))
    if isinstance(movies, dict):
        movies = pd.DataFrame(movies)
    return movies, similarity

movies, similarity = load_data()

# -------------------- RECOMMEND FUNCTION --------------------
def recommend(movie):
    if movie not in movies['title'].values:
        st.error("🎭 Movie not found in our database! Try another one.")
        return [], []
    index = movies[movies['title'] == movie].index[0]
    distances = sorted(list(enumerate(similarity[index])), reverse=True, key=lambda x: x[1])
    recommended_names = []
    recommended_posters = []
    for i in distances[1:6]:
        movie_id = movies.iloc[i[0]].movie_id
        recommended_posters.append(fetch_poster(movie_id))
        recommended_names.append(movies.iloc[i[0]].title)
    return recommended_names, recommended_posters

# -------------------- HEADER --------------------
st.markdown("""
<div class='main-header'>
    <h1>🎬 MovieMagic Recommender</h1>
    <p>Find your next favorite movie — powered by similarity magic 🍿</p>
</div>
""", unsafe_allow_html=True)

# -------------------- SIDEBAR --------------------
with st.sidebar:
    st_lottie(lottie_movie, height=180, key="sidebar_anim")
    st.markdown("### 🌟 About this Project")
    st.markdown("""
    This recommender system uses **cosine similarity** between movie features 
    (like genres, overview, and keywords) to suggest similar movies.  
    Perfect for interview demonstration! 🎯
    """)
    st.markdown("---")
    st.caption("Built with ❤️ using Streamlit + TMDB API")

# -------------------- MAIN APP --------------------
if movies is not None and similarity is not None:
    movie_list = movies['title'].values
    selected_movie = st.selectbox("🎥 Select a movie you like:", movie_list, index=0)

    if st.button("✨ Show Recommendations"):
        with st.spinner("🔍 Analyzing your movie preferences..."):
            names, posters = recommend(selected_movie)

        if names:
            st.subheader(f"🎯 Because you liked *{selected_movie}*:")
            st.markdown("<p class='ai-info'>These are movies with the most similar content and features.</p>", unsafe_allow_html=True)

            cols = st.columns(5)
            for idx, col in enumerate(cols):
                with col:
                    st.markdown(f"""
                    <div class='movie-card'>
                        <img src="{posters[idx]}" alt="{names[idx]}">
                        <div class='movie-title'>{names[idx]}</div>
                    </div>
                    """, unsafe_allow_html=True)
else:
    st.error("⚠️ Data not loaded properly. Please check your .pkl files.")

st.markdown("""
---
<div style='text-align:center; color:#888; padding:1rem;'>
Made with ❤️ using Streamlit • Powered by TMDB  
</div>
""", unsafe_allow_html=True)
