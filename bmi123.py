import streamlit as st
import pickle

# ✅ Load trained model
model = pickle.load(open("bmi_model.pkl", "rb"))

st.title("👩‍🦰 BMI Gender Prediction App")
st.write("Enter your Height and Weight to predict Gender")

# ✅ Input fields
height = st.number_input("Height (in cm)", min_value=50, max_value=250, step=1)
weight = st.number_input("Weight (in kg)", min_value=10, max_value=200, step=1)

# ✅ Prediction button
if st.button("Predict Gender"):
    result = model.predict([[height, weight]])[0]
    
    # Manually map 1 → Male, 0 → Female
    gender = "Male" if result == 1 else "Female"
    
    st.success(f"Predicted Gender: **{gender}**")

