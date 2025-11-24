import numpy as np
import pandas as pd
from sklearn.linear_model import LogisticRegression
from sklearn.model_selection import train_test_split
from sklearn.metrics import roc_auc_score
import pickle
import os

# ---- Generate synthetic data ----
def generate_synthetic_population(n=15000):
    age = np.random.randint(25, 80, size=n)
    sex = np.random.binomial(1, 0.52, size=n)
    bmi = np.random.normal(25, 4, size=n)
    sbp = np.random.normal(128, 15, size=n)
    diabetes = np.random.binomial(1, 0.1, size=n)
    smoking = np.random.binomial(1, 0.2, size=n)
    weekly_minutes = np.random.exponential(scale=90, size=n)

    X_matrix = np.column_stack([age, sex, bmi, sbp, diabetes, smoking, weekly_minutes])
    coefs = np.array([0.05, 0.3, 0.04, 0.02, 0.8, 0.5, -0.002])
    intercept = -8

    logits = intercept + (X_matrix * coefs).sum(axis=1)
    probs = 1 / (1 + np.exp(-logits))
    ihd = np.random.binomial(1, probs)

    df = pd.DataFrame({
        'age': age,
        'sex_male': sex,
        'bmi': bmi,
        'sbp': sbp,
        'diabetes': diabetes,
        'smoking': smoking,
        'weekly_minutes': weekly_minutes,
        'ihd': ihd
    })
    return df

# Ensure the data directory exists
os.makedirs("data", exist_ok=True)
df = generate_synthetic_population()
df.to_csv("data/synthetic_population.csv", index=False)

# ---- Train/test split ----
X = df[['age','sex_male','bmi','sbp','diabetes','smoking','weekly_minutes']]
y = df['ihd']

X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.25, random_state=42)

# ---- Train model ----
model = LogisticRegression(max_iter=2000)
model.fit(X_train, y_train)

# ---- Evaluate ----
yhat = model.predict_proba(X_test)[:,1]
print("AUC:", roc_auc_score(y_test, yhat))

# ---- Save trained model ----
os.makedirs("model", exist_ok=True)
pickle.dump(model, open("model/logreg_model.pkl", "wb"))
print("Model saved!")