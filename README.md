# Student Course Dropout Prediction

## Project Overview
The Student Course Dropout Prediction System is a Machine Learning project that predicts whether a student is likely to drop out or remain active based on their learning engagement and academic activity.

## Technologies Used
- Python
- Pandas
- NumPy
- Scikit-learn
- Random Forest Classifier
- Streamlit
- Jupyter Notebook

## Features
- Student dropout prediction
- Machine Learning model training
- Data analysis and visualisation
- Interactive web application
- Estimated dropout probability

## Input Parameters
The system uses five features:

1. Completion Rate
2. Login Frequency
3. Last Activity (Days Ago)
4. Courses Enrolled
5. Forum Posts Count

## Machine Learning
A Random Forest Classifier is trained using student engagement data to predict dropout status.

**Prediction labels:**
- 0 – Active Student
- 1 – Dropout Student

## Project Structure

```text
student_course_dropout_prediction_ml_project/
│
├── app.py
├── model.ipynb
├── student_dropout_model.pkl
├── requirements.txt
├── student_dataset.xlsx
└── README.md
```

## Installation and Execution

### 1. Clone the repository

```bash
git clone https://github.com/AkhileshMaha/student_course_dropout_prediction_ml_project.git
```

### 2. Navigate to the project folder

```bash
cd student_course_dropout_prediction_ml_project
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Run the application

```bash
streamlit run app.py
```

## Project Objective
To explore how Machine Learning can help identify students who may be at risk of dropping out based on their learning activity.

## Author
Akhilesh Mokashi

## Project Type
Academic Machine Learning Project
