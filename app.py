# import pickle
# import streamlit as st
# import pandas as pd
# import requests
# from streamlit_lottie import st_lottie
# from dotenv import load_dotenv
# import os

# # -------------------- ENV CONFIG --------------------
# load_dotenv()
# TMDB_API_KEY = os.getenv("TMDB_API_KEY")

# # -------------------- PAGE CONFIG --------------------
# st.set_page_config(
#     page_title="🎬 MovieMagic Recommender",
#     page_icon="🍿",
#     layout="wide",
# )

# # -------------------- CUSTOM CSS --------------------
# st.markdown("""
# <style>
# /* --- Global Styles --- */
# body {
#   font-family: 'Poppins', sans-serif;
#   background-color: #0f0f0f;
#   color: #fff;
#   margin: 0;
#   padding: 0;
#   text-align: center;
#   overflow-x: hidden;
# }

# .container {
#   padding: 20px;
# }

# h1 {
#   color: #ff3d3d;
#   font-size: 2.4rem;
#   margin-bottom: 25px;
#   letter-spacing: 1px;
#   text-transform: uppercase;
# }

# /* --- Movie Grid Layout --- */
# .movie-container {
#   display: grid;
#   grid-template-columns: repeat(auto-fit, minmax(220px, 1fr));
#   gap: 25px;
#   padding: 10px;
#   justify-content: center;
# }

# /* --- Movie Card --- */
# .movie-card {
#   background: linear-gradient(160deg, #1a1a1a, #111);
#   border-radius: 15px;
#   overflow: hidden;
#   transition: all 0.4s ease;
#   position: relative;
#   box-shadow: 0 5px 15px rgba(255, 61, 61, 0.1);
#   cursor: pointer;
#   animation: fadeIn 0.6s ease-in-out;
# }

# .movie-card:hover {
#   transform: translateY(-10px) scale(1.04);
#   box-shadow: 0 15px 30px rgba(255, 61, 61, 0.25);
# }

# /* --- Movie Image --- */
# .movie-card img {
#   width: 100%;
#   height: 320px;
#   object-fit: cover;
#   border-bottom: 2px solid #ff3d3d;
#   transition: all 0.4s ease;
# }

# .movie-card:hover img {
#   transform: scale(1.08);
#   filter: brightness(1.15);
# }

# /* --- Movie Info --- */
# .movie-title {
#   padding: 15px 18px 20px;
#   text-align: justify;
#   color: #fff;
#   font-weight: 600;
#   font-size: 1.05rem;
#   line-height: 1.4;
#   min-height: 60px;
# }

# .movie-card p {
#   color: #cfcfcf;
#   font-size: 0.9rem;
#   margin: 0;
#   line-height: 1.5;
#   text-align: justify;
# }

# /* --- Hover Label --- */
# .movie-card::before {
#   content: "🎬 Recommended";
#   position: absolute;
#   top: 10px;
#   left: 10px;
#   background: #ff3d3d;
#   color: #fff;
#   padding: 5px 10px;
#   border-radius: 8px;
#   font-size: 0.75rem;
#   font-weight: 600;
#   opacity: 0;
#   transform: translateY(-10px);
#   transition: all 0.3s ease;
# }

# .movie-card:hover::before {
#   opacity: 1;
#   transform: translateY(0);
# }

# /* --- Animation --- */
# @keyframes fadeIn {
#   from { opacity: 0; transform: translateY(20px); }
#   to { opacity: 1; transform: translateY(0); }
# }

# /* --- Responsive --- */
# @media (max-width: 1024px) {
#   h1 { font-size: 2rem; }
#   .movie-card img { height: 300px; }
# }

# @media (max-width: 768px) {
#   .movie-card img { height: 250px; }
#   .movie-title { font-size: 0.95rem; }
# }

# @media (max-width: 480px) {
#   h1 { font-size: 1.6rem; }
#   .movie-card img { height: 220px; }
# }
# </style>
# """, unsafe_allow_html=True)

# # -------------------- LOAD LOTTIE --------------------
# def load_lottie_url(url):
#     try:
#         r = requests.get(url)
#         if r.status_code != 200:
#             return None
#         return r.json()
#     except:
#         return None

# lottie_movie = load_lottie_url("https://assets9.lottiefiles.com/packages/lf20_ktwnwv5m.json")

# # -------------------- FETCH POSTER --------------------
# def fetch_poster(movie_id):
#     if not TMDB_API_KEY:
#         st.error("⚠️ TMDB API key missing! Add it in your .env file.")
#         return "https://via.placeholder.com/500x750/cccccc/000000?text=No+API+Key"
#     try:
#         url = f"https://api.themoviedb.org/3/movie/{movie_id}?api_key={TMDB_API_KEY}&language=en-US"
#         response = requests.get(url, timeout=5)
#         response.raise_for_status()
#         data = response.json()
#         poster_path = data.get('poster_path')
#         if poster_path:
#             return "https://image.tmdb.org/t/p/w500/" + poster_path
#     except:
#         pass
#     return "https://via.placeholder.com/500x750/cccccc/000000?text=No+Image"

# # -------------------- LOAD DATA --------------------
# @st.cache_data
# def load_data():
#     movies = pickle.load(open('movie_list.pkl', 'rb'))
#     similarity = pickle.load(open('similarity1.pkl', 'rb'))
#     if isinstance(movies, dict):
#         movies = pd.DataFrame(movies)
#     return movies, similarity

# movies, similarity = load_data()

# # -------------------- RECOMMEND FUNCTION --------------------
# def recommend(movie):
#     if movie not in movies['title'].values:
#         st.error("🎭 Movie not found in our database! Try another one.")
#         return [], []
#     index = movies[movies['title'] == movie].index[0]
#     distances = sorted(list(enumerate(similarity[index])), reverse=True, key=lambda x: x[1])
#     recommended_names = []
#     recommended_posters = []
#     for i in distances[1:6]:
#         movie_id = movies.iloc[i[0]].movie_id
#         recommended_posters.append(fetch_poster(movie_id))
#         recommended_names.append(movies.iloc[i[0]].title)
#     return recommended_names, recommended_posters

# # -------------------- HEADER --------------------
# st.markdown("""
# <div class='main-header'>
#     <h1>🎬 MovieMagic Recommender</h1>
#     <p>Find your next favorite movie — powered by similarity magic 🍿</p>
# </div>
# """, unsafe_allow_html=True)

# # -------------------- SIDEBAR --------------------
# with st.sidebar:
#     st_lottie(lottie_movie, height=180, key="sidebar_anim")
#     st.markdown("### 🌟 About this Project")
#     st.markdown("""
#     This recommender system uses **cosine similarity** between movie features 
#     (like genres, overview, and keywords) to suggest similar movies.  
#     Perfect for interview demonstration! 🎯
#     """)
#     st.markdown("---")
#     st.caption("Built with ❤️ using Streamlit + TMDB API")

# # -------------------- MAIN APP --------------------
# if movies is not None and similarity is not None:
#     movie_list = movies['title'].values
#     selected_movie = st.selectbox("🎥 Select a movie you like:", movie_list, index=0)

#     if st.button("✨ Show Recommendations"):
#         with st.spinner("🔍 Analyzing your movie preferences..."):
#             names, posters = recommend(selected_movie)

#         if names:
#             st.subheader(f"🎯 Because you liked *{selected_movie}*:")
#             st.markdown("<p class='ai-info'>These are movies with the most similar content and features.</p>", unsafe_allow_html=True)

#             cols = st.columns(5)
#             for idx, col in enumerate(cols):
#                 with col:
#                     st.markdown(f"""
#                     <div class='movie-card'>
#                         <img src="{posters[idx]}" alt="{names[idx]}">
#                         <div class='movie-title'>{names[idx]}</div>
#                     </div>
#                     """, unsafe_allow_html=True)
# else:
#     st.error("⚠️ Data not loaded properly. Please check your .pkl files.")

# st.markdown("""
# ---
# <div style='text-align:center; color:#888; padding:1rem;'>
# Made with ❤️ using Streamlit • Powered by TMDB  
# </div>
# """, unsafe_allow_html=True)




import pickle
import streamlit as st
import pandas as pd
import requests
from streamlit_lottie import st_lottie
from dotenv import load_dotenv
import os
import random
import time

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
@import url('https://fonts.googleapis.com/css2?family=Poppins:wght@300;400;600;700&display=swap');

/* General Styles */
* {margin:0; padding:0; box-sizing:border-box;}
body {font-family: 'Poppins', sans-serif; background: linear-gradient(135deg, #0f0f0f, #1a1a2e, #16213e); color: #fff;}
h1,h2,h3,h4,h5,h6 {margin:0;}
.stButton button {cursor:pointer;}

/* Header */
.main-header {
    background: linear-gradient(135deg, #ff3d3d, #ff6b6b);
    padding: 40px 30px; border-radius: 20px;
    margin-bottom: 40px;
    text-align: center;
    box-shadow: 0 15px 35px rgba(255,61,61,0.3);
    position: relative; overflow:hidden;
    transition: all 0.5s ease;
}
.main-header h1 {font-size:3.5rem; text-shadow: 3px 3px 10px rgba(0,0,0,0.4);}
.main-header p {font-size:1.3rem; opacity:0.95;}
.main-header:hover {transform: scale(1.02);}

/* Stats Container */
.stats-container {display:grid; grid-template-columns: repeat(auto-fit,minmax(200px,1fr)); gap:20px; margin:30px 0;}
.stat-card {
    background: linear-gradient(135deg,#667eea,#764ba2);
    padding:25px 20px;
    border-radius:20px;
    text-align:center;
    box-shadow: 0 8px 25px rgba(0,0,0,0.2);
    transition: all 0.3s ease;
    border: 1px solid rgba(255,255,255,0.1);
}
.stat-card:hover {transform: translateY(-8px); box-shadow: 0 15px 35px rgba(0,0,0,0.4);}
.stat-number {font-size:2.8rem; font-weight:bold; background: linear-gradient(45deg,#fff,#f0f0f0); -webkit-background-clip: text; -webkit-text-fill-color: transparent;}
.stat-label {font-size:1rem; opacity:0.9; font-weight:500;}

/* Movie Cards */
.movie-grid {display:grid; grid-template-columns: repeat(auto-fit,minmax(250px,1fr)); gap:25px; padding:20px 0;}
.movie-card {background: linear-gradient(145deg,#1e1e1e,#2a2a2a); border-radius:20px; overflow:hidden; transition: all 0.4s ease; position:relative; box-shadow:0 10px 30px rgba(0,0,0,0.3); border:1px solid rgba(255,61,61,0.1);}
.movie-card:hover {transform: translateY(-12px) scale(1.05); box-shadow:0 25px 50px rgba(255,61,61,0.25); border-color: rgba(255,61,61,0.3);}
.movie-card img {width:100%; height:350px; object-fit:cover; transition: all 0.4s ease;}
.movie-card:hover img {transform: scale(1.12); filter: brightness(1.15) contrast(1.05);}
.movie-info {padding:20px; text-align:center; background: linear-gradient(transparent, rgba(0,0,0,0.9));}
.movie-title {font-size:1.2rem; font-weight:600; margin-bottom:8px; line-height:1.4; color:#fff;}
.movie-rating {background: linear-gradient(45deg,#ffd700,#ff6b00); color:#000; padding:6px 12px; border-radius:20px; font-weight:bold; font-size:0.85rem; display:inline-block; box-shadow:0 4px 15px rgba(255,215,0,0.3);}

/* Buttons */
.stButton button {background: linear-gradient(135deg,#ff3d3d,#ff6b6b); color:white; border:none; padding:15px 30px; border-radius:15px; font-size:1.1rem; font-weight:600; transition: all 0.3s ease; width:100%;}
.stButton button:hover {transform: translateY(-3px); box-shadow:0 10px 25px rgba(255,61,61,0.4);}

/* Progress Bar */
.stProgress > div > div {background: linear-gradient(90deg,#ff3d3d,#ff6b6b); border-radius:10px;}

/* Footer */
footer {visibility:hidden;}

/* Responsive */
@media(max-width:768px){
    .main-header h1 {font-size:2.5rem;}
    .main-header p {font-size:1.1rem;}
    .movie-grid {grid-template-columns: repeat(auto-fit,minmax(200px,1fr)); gap:20px;}
    .stats-container {grid-template-columns: repeat(2,1fr);}
}
@media(max-width:480px){
    .main-header h1 {font-size:2rem;}
    .movie-grid {grid-template-columns: 1fr;}
    .stats-container {grid-template-columns:1fr;}
}
</style>
""", unsafe_allow_html=True)

# -------------------- LOAD LOTTIE --------------------
def load_lottie_url(url):
    try:
        r = requests.get(url)
        if r.status_code != 200: return None
        return r.json()
    except:
        return None

lottie_movie = load_lottie_url("https://assets9.lottiefiles.com/packages/lf20_ktwnwv5m.json")
lottie_popcorn = load_lottie_url("https://assets1.lottiefiles.com/packages/lf20_jcikwtux.json")

# -------------------- LOAD DATA --------------------
@st.cache_data
def load_data():
    try:
        movies = pickle.load(open('movie_list.pkl', 'rb'))
        similarity = pickle.load(open('similarity1.pkl', 'rb'))
        if isinstance(movies, dict): movies = pd.DataFrame(movies)
        return movies, similarity
    except Exception as e:
        st.error(f"Error loading data: {e}")
        return None, None

movies, similarity = load_data()

# -------------------- FETCH POSTERS --------------------
def fetch_poster(movie_id):
    if not TMDB_API_KEY: return "https://via.placeholder.com/500x750/333333/ffffff?text=No+Poster"
    try:
        url = f"https://api.themoviedb.org/3/movie/{movie_id}?api_key={TMDB_API_KEY}&language=en-US"
        response = requests.get(url, timeout=5)
        response.raise_for_status()
        data = response.json()
        poster_path = data.get('poster_path')
        if poster_path: return "https://image.tmdb.org/t/p/w500/" + poster_path
    except: pass
    return "https://via.placeholder.com/500x750/333333/ffffff?text=No+Poster"

def fetch_movie_details(movie_id):
    if not TMDB_API_KEY: return None
    try:
        url = f"https://api.themoviedb.org/3/movie/{movie_id}?api_key={TMDB_API_KEY}&language=en-US"
        response = requests.get(url, timeout=5)
        response.raise_for_status()
        return response.json()
    except: return None

# -------------------- RECOMMEND FUNCTION --------------------
def recommend(movie):
    if movie not in movies['title'].values: return [], [], []
    index = movies[movies['title'] == movie].index[0]
    distances = sorted(list(enumerate(similarity[index])), reverse=True, key=lambda x: x[1])
    recommended_names, recommended_posters, recommended_ids = [], [], []
    for i in distances[1:6]:
        movie_id = movies.iloc[i[0]].movie_id
        recommended_posters.append(fetch_poster(movie_id))
        recommended_names.append(movies.iloc[i[0]].title)
        recommended_ids.append(movie_id)
    return recommended_names, recommended_posters, recommended_ids

# -------------------- HEADER --------------------
col1, col2 = st.columns([3,1])
with col1:
    st.markdown(f"""
    <div class='main-header'>
        <h1>🎬 MovieMagic AI Recommender</h1>
        <p>Discover Your Next Favorite Movie with AI Suggestions</p>
    </div>
    """, unsafe_allow_html=True)
with col2:
    if lottie_popcorn: st_lottie(lottie_popcorn, height=120)

# -------------------- INTERACTIVE STATS --------------------
st.markdown("### 📊 Movie Database Overview")
col1, col2, col3 = st.columns(3)
with col1:
    st.markdown(f"<div class='stat-card'><div class='stat-number'>{len(movies) if movies is not None else 0}</div><div class='stat-label'>Total Movies</div></div>", unsafe_allow_html=True)
with col2:
    st.markdown(f"<div class='stat-card'><div class='stat-number'>{random.randint(5,20)}</div><div class='stat-label'>Personal Picks</div></div>", unsafe_allow_html=True)
with col3:
    st.markdown(f"<div class='stat-card'><div class='stat-number'>AI</div><div class='stat-label'>Smart Matching</div></div>", unsafe_allow_html=True)

# -------------------- SIDEBAR --------------------
with st.sidebar:
    if lottie_movie: st_lottie(lottie_movie, height=150)
    st.markdown("### 🎯 How It Works")
    st.markdown("""
    1. **Analyzes** movie features
    2. **Calculates** similarity using cosine similarity
    3. **Recommends** similar movies
    """)
    st.markdown("---")
    if st.button("🎲 Random Movie"):
        if movies is not None:
            rand_movie = random.choice(movies['title'].values)
            st.success(f"Try: **{rand_movie}**")

# -------------------- MAIN RECOMMENDATION --------------------
st.markdown("### 🎭 Find Your Next Favorite Movie")
if movies is not None:
    selected_movie = st.selectbox("Select a movie or type:", movies['title'].values)
    if st.button("**✨ Get AI Recommendations**"):
        with st.spinner("🤖 AI is analyzing movie patterns..."):
            progress = st.progress(0)
            for i in range(100): time.sleep(0.01); progress.progress(i+1)
            names, posters, ids = recommend(selected_movie)
        if names:
            st.balloons()
            st.success(f"**🎉 Found 5 movies similar to '{selected_movie}'**")
            cols = st.columns(5)
            for idx,col in enumerate(cols):
                with col:
                    details = fetch_movie_details(ids[idx])
                    rating = details.get('vote_average','N/A') if details else 'N/A'
                    rating_disp = f"⭐ {rating}/10" if rating != 'N/A' else "⭐ --"
                    st.markdown(f"""
                    <div class='movie-card'>
                        <div class='movie-rating'>{rating_disp}</div>
                        <img src="{posters[idx]}" alt="{names[idx]}">
                        <div class='movie-info'>
                            <div class='movie-title'>{names[idx]}</div>
                        </div>
                    </div>
                    """, unsafe_allow_html=True)
else:
    st.error("⚠️ Could not load movie data.")

# -------------------- FOOTER --------------------
st.markdown("---")
st.markdown("<div style='text-align:center;color:#888;padding:20px;'><h3>Ready for Movie Night? 🍿</h3><p>Built with ❤️ using Streamlit & TMDB API</p></div>", unsafe_allow_html=True)






















































