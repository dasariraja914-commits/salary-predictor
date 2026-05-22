import pandas as pd
import streamlit as st
from sklearn.linear_model import LinearRegression

# Load dataset
data = pd.read_csv("salary.csv")

# Input and output
X = data[['Experience']]
y = data['Salary']

# Train model
model = LinearRegression()
model.fit(X, y)

# Title
st.title("Salary Prediction System")

# Input box
exp = st.number_input(
    "Enter Years of Experience",
    min_value=0.0
)

# Button
if st.button("Predict Salary"):

    prediction = model.predict([[exp]])

    st.success(
        f"Predicted Salary: ₹ {prediction[0]:.2f}"
    )