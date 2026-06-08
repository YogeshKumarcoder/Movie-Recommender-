import streamlit as st
import pandas as pd
import requests
import pickle
from dotenv import load_dotenv
import os
session = requests.Session()
load_dotenv()
api_key = os.getenv("api_key")

def fetch_poster(movie_id):
    try:
        url = f"https://api.themoviedb.org/3/movie/{movie_id}?api_key={api_key}"
        response = session.get(url, timeout=10)
        data = response.json()
        print(f"ID: {movie_id} | poster: {data.get('poster_path')} | adult: {data.get('adult')}")
        poster_path = data.get('poster_path')
        if poster_path:
            return "https://image.tmdb.org/t/p/w500" + poster_path
    except Exception as e:
        print(f"Error {movie_id}: {e}")
    return "https://placehold.co/500x750?text=No+Poster"

def recommend(movie):
    movie_index = movies[movies['title'] == movie].index[0]
    distances = similarity[movie_index]
    movies_list = sorted(
        list(enumerate(distances)),
        key=lambda x: x[1],
        reverse=True
    )[1:6]

    recommended_movies = []
    recommended_posters = []

    for i in movies_list:
        movie_id = movies.iloc[i[0]].movie_id
        recommended_movies.append(movies.iloc[i[0]].title)
        recommended_posters.append(fetch_poster(movie_id))

    return recommended_movies, recommended_posters


movies_dict = pickle.load(open('movies_dict.pkl', 'rb'))
movies = pd.DataFrame(movies_dict)
similarity = pickle.load(open('similarity.pkl', 'rb'))

st.title('Movie Recommender System')

selected_movie_name = st.selectbox('Select Movie to recommend', movies['title'].values)

if st.button('Recommend'):
    movie_names, movie_posters = recommend(selected_movie_name)
    cols = st.columns(5)
    for idx in range(5):
        with cols[idx]:
            if movie_posters[idx]:
                st.image(movie_posters[idx], use_container_width=True)
            else:
                st.write("🎬 No Poster")
            st.caption(movie_names[idx])