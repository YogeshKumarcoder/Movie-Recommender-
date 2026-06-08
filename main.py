import streamlit as st
import pandas as pd

import pickle
movies_list = pickle.load(open('movies_dict.pkl', 'rb'))
movies_list = movies_list['title'].values.tolist()


st.title('Movie Recommender System')

option = st.selectbox('Select Movie to recommend')