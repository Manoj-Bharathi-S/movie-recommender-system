import streamlit as st
import pickle
import pandas as pd
import requests
st.title('Movie Recommender System')

movies_dict = pickle.load(open('movie.pkl','rb'))
# movies = pickle.load(open('movie.pkl', 'rb'))
movies = pd.DataFrame(movies_dict)
similarity = pickle.load(open('similarity.pkl','rb'))


option = st.selectbox(
    'Select a movie ?',
    movies['title'].values
)

def fetch_poster(movie_id):
    response = requests.get(f'https://api.themoviedb.org/3/movie/{movie_id}?api_key={api_key}')
    data = response.json()
    return data['poster_path']


def recommend(movie):
    movie_index = movies[movies['title'] == movie].index[0]
    distance = similarity[movie_index]
    movie_list = sorted(list(enumerate(distance)),reverse=True,key=lambda x : x[1])[1:6]

    recommended = []
    poster = []
    for i in  movie_list:
        recommended.append(movies.iloc[i[0]].title)
    return recommended


if st.button('Recommend'):
    for i in recommend(option):
        st.write(i)
    st.write(option)