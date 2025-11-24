pimport streamlit as st
import numpy as np
import pickle

# Load trained logistic regression model
model = pickle.load(open("model/logreg_model.pkl", "rb"))

st.title("IHD Risk Prediction & Physical Activity Planner")

st.write("Enter your details below to estimate your risk and see improvements if you increase activity.")

age = st.number_input("Age", min_value=18, max_value=100, value=40)
sex = st.selectbox("Sex", ["Female", "Male"])
bmi = st.number_input("BMI", min_value=10.0, max_value=60.0, value=24.0)
sbp = st.number_input("Systolic BP (SBP)", min_value=80, max_value=220, value=120)
diabetes = st.checkbox("Diabetes")
smoking = st.checkbox("Smoking")
weekly_minutes = st.number_input("Weekly active minutes", min_value=0, max_value=3000, value=30)

# Convert to ML format
features = np.array([[ 
    age,
    1 if sex == "Male" else 0,
    bmi,
    sbp,
    1 if diabetes else 0,
    1 if smoking else 0,
    weekly_minutes
]])

# Predict baseline risk
prob = model.predict_proba(features)[0][1]

st.metric("Predicted IHD Risk", f"{prob:.2%}")

# Simulate physical activity intervention
if st.button("Simulate WHO Target (150 min/week)"):
    modified = features.copy()
    modified[0][-1] = 150
    new_prob = model.predict_proba(modified)[0][1]

    st.write(f"Risk after intervention: **{new_prob:.2%}**")
    st.write(f"Reduction: **{(prob - new_prob)*100:.2f}%**")