import streamlit as st
import pickle
import pandas as pd
import requests

movies = pickle.load(open("movies.pkl", "rb"))
similarity = pickle.load(open("similarity.pkl", "rb"))

# UI + recommend logic here
def recommend(movie):
    index = new_movies[new_movies['title'] == movie].index[0]
    distances = similarity[index]
    movies_list = sorted(list(enumerate(distances)), reverse = True, key = lambda x:x[1])[1:6]

    for i in movies_list:
        print(new_movies.iloc[i[0]].title)