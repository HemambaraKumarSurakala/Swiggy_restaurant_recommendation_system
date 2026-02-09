# Swiggy_restaurant_recommendation_system
Swiggy_restaurant_recommendation_system

Project Overview:
This project builds a restaurant recommendation system using Swiggy restaurant data.
The system recommends restaurants based on user preferences such as city, cuisine, rating, and cost using Cosine Similarity and displays results through a Streamlit web application.
The project demonstrates data cleaning, preprocessing, feature encoding and similarity-based recommendations.

Problem Statement:

To build a recommendation system that:
1. Suggests restaurants based on user-selected preferences
2. Handles real-world messy data (text-based ratings, costs, etc.)
3. Provides a simple and user-friendly interface for recommendations

Skills & Technologies Used:
1. Python
2. Pandas, NumPy
3. Scikit-learn
4. OneHotEncoder
5. Cosine Similarity
6. Streamlit

Dataset:
1. Input File: swiggy.csv
2. Key Columns Used
3. Categorical: city, cuisine
4. Numerical: rating, rating_count, cost
5. Dropped: lic_no, link, address, menu, id

Project Workflow:
1️. Data Cleaning

Removed duplicate records:
1.Handled missing values
2. Converted ratings from text to float
3. Cleaned rating_count by extracting numeric values
4. Cleaned cost by extracting numeric values
5. Removed irrelevant columns
6.Saved cleaned dataset as:
 a. Swiggy_clean.csv

Feature Engineering & Preprocessing:
1. Reduced high-cardinality features:
 a. Kept top 20 cities
 b. Kept top 50 cuisines
 c. Grouped others as "Other City" / "Other Cuisine"
2. Applied One-Hot Encoding to categorical features
3. Combined encoded categorical features with numerical features
4. Saved outputs:
   a. encoded_data.csv
   b. encoder.pkl

Recommendation Logic:
1. Converted user input into a numerical vector
2. Used Cosine Similarity to compare user preferences with all restaurants
3. Selected top N most similar restaurants
4. Mapped results back to human-readable data

Streamlit Application:
1. Interactive UI to select:
a. City
b. Cuisine
c. Minimum rating
d. Maximum cost
2. Displays top 5 recommended restaurants in a table
3. Handles no-result scenarios gracefully

The following files are in the same folder:
1. Swiggy_clean.csv
2. encoded_data.csv
3. encoder.pkl

Output:
The app displays:
1.Restaurant Name
2. City
3. Cuisine
4. Rating
5. Rating Count
6. Cost
Based on similarity to user preferences.

Key Insights:
Similarity-based recommendations
Reducing categorical cardinality improves memory usage and performance
Cosine similarity is efficient and easy to interpret
Streamlit enables quick deployment of data applications

Conclusion:
This project demonstrates a practical recommendation system using real-world data.
