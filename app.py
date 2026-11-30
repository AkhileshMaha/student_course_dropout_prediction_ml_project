import streamlit as st
import pandas as pd
import joblib
from pathlib import Path

# Load the trained model saved from model.ipynb
BASE_DIR = Path(__file__).resolve().parent
MODEL_PATH = BASE_DIR / "student_dropout_model.pkl"

FEATURES = [
    "completion_rate",
    "login_frequency",
    "last_activity_days_ago",
    "courses_enrolled",
    "forum_posts_count",
]

st.set_page_config(
    page_title="Student Dropout Prediction",
    page_icon="🎓",
    layout="centered"
)

st.title("Student Dropout Prediction System")
st.write("Enter the student's details below to predict the dropout status.")

# Check whether the trained model is in the same folder as this file
if not MODEL_PATH.is_file():
    st.error(
        "Model file not found. Put 'student_dropout_model.pkl' "
        "in the same folder as app.py."
    )
    st.stop()

# Load model
model = joblib.load(MODEL_PATH)

# Student details
with st.form("student_form"):
    completion_rate = st.number_input(
        "Completion Rate", min_value=0.0, max_value=1.0,
        value=0.45, step=0.05
    )
    login_frequency = st.number_input(
        "Login Frequency", min_value=0.0, value=3.2, step=0.1
    )
    last_activity_days_ago = st.number_input(
        "Last Activity (days ago)", min_value=0, value=12, step=1
    )
    courses_enrolled = st.number_input(
        "Courses Enrolled", min_value=1, value=4, step=1
    )
    forum_posts_count = st.number_input(
        "Forum Posts Count", min_value=0, value=2, step=1
    )

    submitted = st.form_submit_button("Predict")

if submitted:
    # Keep the same feature names and order used when training the model
    student = pd.DataFrame([[
        completion_rate,
        login_frequency,
        last_activity_days_ago,
        courses_enrolled,
        forum_posts_count
    ]], columns=FEATURES)

    prediction = int(model.predict(student)[0])

    # In model.ipynb: label 1 = Dropout, label 0 = Active
    if prediction == 1:
        st.error("Prediction: Student is likely to Drop Out.")
    else:
        st.success("Prediction: Student is likely to Remain Active.")

    # Show probability when the trained model supports it
    if hasattr(model, "predict_proba"):
        probabilities = model.predict_proba(student)[0]
        classes = list(model.classes_)
        if 1 in classes:
            dropout_probability = float(probabilities[classes.index(1)])
            st.metric("Estimated dropout probability", f"{dropout_probability:.1%}")
