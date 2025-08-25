import streamlit as st
import pickle
import pandas as pd 

def recommend(movie):
    # Get index of the movie
    try:
        movie_index = movies[movies['title'] == movie].index[0]
    except IndexError:
        return ["Movie not found in database"]

    # Get similarity distances
    distances = similarity[movie_index]
    movie_list = sorted(list(enumerate(distances)), reverse=True, key=lambda x: x[1])[1:6]  
    
    
    #Top 5 similar movies excluding the movie itself

    recommended_movies = []
    for i in movie_list:
        recommended_movies.append(movies.iloc[i[0]].title)
    return recommended_movies        

# Load data
movies_dict = pickle.load(open('movies_dict.pkl', 'rb'))
movies = pd.DataFrame(movies_dict) 


similarity = pickle.load(open('similarity.pkl', 'rb'))

# Streamlit UI
st.title("🎬 Movie Recommender System")

selected_movie_name = st.selectbox(
    "How would you like to contacted?",
    movies['title'].values
)

if st.button('Recommend'):
    recommended_movie_names = recommend(selected_movie_name)
    for i in recommended_movie_names:
        st.write("👉", i )
