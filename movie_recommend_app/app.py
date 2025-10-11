import streamlit as st
import pandas as pd
import pickle
import requests

def fetch_poster(movie_title):
    api_key = "efa24665"
    url = f"http://www.omdbapi.com/?t={movie_title}&apikey={api_key}"
    response = requests.get(url)
    data = response.json()

    if 'Poster' in data and data['Poster'] != "N/A":
        return data['Poster']
    else:
        return "There is no posters"

def recommend(movie):
    movie_index = movies[movies['title'] == movie].index[0]
    distances = similarity[movie_index]
    movies_list = sorted(list(enumerate(distances)), reverse=True, key=lambda x: x[1])[1:6]

    recommended_movies = []
    recommended_posters = []
    for i in movies_list:
        title = movies.iloc[i[0]]['title']
        recommended_movies.append(title)
        recommended_posters.append(fetch_poster(title))
    return recommended_movies,recommended_posters


movies_dict = pickle.load(open('movie_dict.pkl','rb'))
movies = pd.DataFrame(movies_dict)
similarity = pickle.load(open('similarity.pkl','rb'))

st.title('Movie Recommender System')

select_movie_name = st.selectbox(
'Choose a movie:',
movies['title'].values)

if st.button('Recommend'):
    names,posters = recommend(select_movie_name)
    
    col1, col2, col3, col4, col5 = st.columns(5)
    cols =[col1, col2, col3, col4, col5]

    for i in range(5):
        with cols[i]:
            st.text(names[i])
            st.image(posters[i])
    
# http://www.omdbapi.com/?t=AVATAR
#https://m.media-amazon.com/images/