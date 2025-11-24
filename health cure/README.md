IHD Risk Prediction & Physical Activity Improvement App

Overview

Ischemic Heart Disease (IHD) is the leading cause of death in India, and one major contributor is sedentary lifestyle.
This project predicts an individual’s risk of IHD using Machine Learning and shows how increasing physical activity (according to WHO’s 150 min/week guideline) can reduce that risk.

The system provides a simple, interactive web-based interface for users to input their health data and instantly visualize improvements.


Features

Predicts the user’s risk of Ischemic Heart Disease
Accepts multiple health-related inputs
Calculates risk based on a trained ML model
Shows improved IHD risk after applying WHO-recommended activity levels
Clean Streamlit frontend
User-friendly interface with real-time updates


Technologies / Tools Used

Python 3.14
Streamlit (Frontend UI)
Numpy, Pandas
Scikit-Learn (Logistic Regression Model)
Matplotlib / Seaborn (Used in the notebook)
Jupyter Notebook (for training the model)

Project Structure

IHD_Project/
│
├── app.py
├── requirements.txt
│
├── model/
│     └── logreg_model.pkl
│
├── data/
│     └── synthetic_population.csv
│
└── notebooks/
      └── analysis.ipynb



Steps to Install & Run the Project

1️.Clone the repository

2️.Install dependencies

pip install -r requirements.txt

3️.Run the Streamlit app
python -m streamlit run app.py


Instructions for Testing

1. Open the app in your browser at
http://localhost:8501


2. Enter sample user details:

Age
BMI
BP
Diabetes
Smoking
Weekly activity minutes

3. Click the button to simulate WHO’s 150 min/week activity.

4. Verify:

Predicted IHD risk
New risk after intervention
Risk reduction