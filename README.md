# Student Performance Analysis

## Overview

This project analyzes student performance using data analytics and machine learning techniques. It evaluates how factors such as study hours, sleep hours, and attendance influence academic outcomes, and builds predictive models to estimate grades and pass/fail status.

---

## Key Features

* End-to-end data analysis pipeline
* Data cleaning and preprocessing
* MySQL database integration
* Exploratory Data Analysis (EDA)
* Regression model for grade prediction
* Classification model for pass/fail prediction
* Interactive Power BI dashboard
* Streamlit web application for real-time predictions

---

## Tech Stack

* Language: Python
* Libraries: Pandas, NumPy, Scikit-learn, Seaborn, Matplotlib
* Database: MySQL
* Visualization: Power BI
* Web Framework: Streamlit

---

## Project Structure

```
Student Performance Analysis/
│
├── data/
│   └── data.csv
│
├── src/
│   ├── data_cleaning.py
│   ├── db_connection.py
│   ├── eda.py
│   ├── regression.py
│   ├── classification.py
│
├── output/
│   └── plots/
│
├── app.py
├── main.py
└── README.md
```

---

## Workflow

### Data Preprocessing

* Renamed columns for consistency
* Created `pass_fail` target variable

### Data Storage

* Stored cleaned data in a MySQL database

### Exploratory Data Analysis

* Generated statistical summaries
* Visualized relationships between variables

### Machine Learning

Regression Model

* Algorithm: Linear Regression
* Purpose: Predict student grades
* Performance: R² ≈ 0.66

Classification Model

* Algorithm: Logistic Regression
* Purpose: Predict pass/fail status
* Performance: Accuracy ≈ 0.88

---

## Power BI Dashboard

The dashboard includes:

* KPI metrics (Average Grades, Study Hours, Pass Rate)
* Study Hours vs Grades analysis
* Pass vs Fail distribution
* Attendance impact on performance
* Interactive filters

---

## Streamlit Application

The application allows users to:

* Input study hours, sleep hours, and attendance
* Predict student grade and pass/fail outcome

---

## How to Run

Install dependencies:

```
pip install -r requirements.txt
```

Run pipeline:

```
python main.py
```

Run Streamlit app:

```
streamlit run app.py
```

---

## Key Insights

* Study hours have a strong positive impact on grades
* Attendance significantly influences performance
* Sleep shows moderate correlation with outcomes

---

## Future Enhancements

* Add additional features such as behavioral factors
* Improve model performance using advanced algorithms
* Deploy the application to cloud platforms

---

## Author

Mariya Roseline A

---

## Conclusion

This project demonstrates a complete data analytics workflow, combining data preprocessing, machine learning, and visualization. It reflects practical skills required for data analyst and entry-level data science roles.
