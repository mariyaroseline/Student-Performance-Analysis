import pandas as pd
from sklearn.linear_model import LinearRegression
from src.db_connection import get_connection


def run_regression():
    # Load data from database
    conn = get_connection()
    query = "SELECT study_hours, sleep_hours, attendance, grades FROM performance"
    df = pd.read_sql(query, conn)
    conn.close()

    # Define features and target
    X = df[["study_hours", "sleep_hours", "attendance"]]
    y = df["grades"]

    # Initialize and train model
    model = LinearRegression()
    model.fit(X, y)

    # Display results
    print("Regression Results")
    print("Coefficients:", model.coef_)
    print("Intercept:", model.intercept_)
    print("R² Score:", model.score(X, y))


if __name__ == "__main__":
    run_regression()