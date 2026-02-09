import streamlit as st
import pandas as pd
import numpy as np
import pickle
from sklearn.metrics.pairwise import cosine_similarity

st.title("Swiggy Restaurant Recommendation System")

# Load files
cleaned_df = pd.read_csv("Swiggy_clean.csv")
encoded_df = pd.read_csv("encoded_data.csv")
with open("encoder.pkl", "rb") as file:
    encoder = pickle.load(file)

#st.title("Swiggy Restaurant Recommendation System")

# User Inputs
city = st.selectbox("Select City", sorted(cleaned_df["city"].unique()))
cuisine = st.selectbox("Select Cuisine", sorted(cleaned_df["cuisine"].unique()))
#name = st.selectbox("Select Name", sorted(cleaned_df["name"].unique()))
ratings = st.slider("Minimum Rating", 1.0, 5.0, 4.0)
costs = st.slider("Maximum Cost", 50, 1000, 300)

# Filter data based on user input
filtered_df = cleaned_df[
  #  (cleaned_df["name"] == name) &
    (cleaned_df["city"] == city) &
    (cleaned_df["cuisine"] == cuisine) &
    (cleaned_df["rating"] >= ratings) &
    (cleaned_df["cost"] <= costs)
]

if len(filtered_df) == 0:
    st.warning("No restaurants found. Try changing filters.")
else:
    # Take first matching restaurant
    #index = filtered_df.index[0]

    # Compute similarity
    user_cat = encoder.transform([[city, cuisine]])
    user_vector = np.concatenate([[ratings, 50, costs], user_cat[0]])
    
    similarity = cosine_similarity([user_vector], encoded_df)[0]
    top_indices = similarity.argsort()[::-1][:5]
    
    results = cleaned_df.iloc[top_indices]
    st.subheader("Recommended Restaurants")
    st.dataframe(results[["name", "city", "cuisine", "rating",'rating_count', "cost"]])
