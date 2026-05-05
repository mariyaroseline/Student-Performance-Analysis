import pandas as pd
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import confusion_matrix, classification_report
from src.db_connection import get_connection


def run_classification():
   
    # Load data from database
    conn = get_connection()
    query = "SELECT study_hours, sleep_hours, attendance, pass_fail FROM performance"
    df = pd.read_sql(query, conn)
    conn.close()

    # Define features and target
    X = df[["study_hours", "sleep_hours", "attendance"]]
    y = df["pass_fail"]

    # Initialize and train model (FIXED: max_iter added)
    model = LogisticRegression(max_iter=1000)
    model.fit(X, y)

    # Predictions
    y_pred = model.predict(X)

    # Accuracy
    accuracy = model.score(X, y)

    # Display results
    print("Classification Results")
    print(f"Accuracy: {accuracy:.2f}")
    print("Confusion Matrix:\n", confusion_matrix(y, y_pred))
    print("Classification Report:\n", classification_report(y, y_pred))


if __name__ == "__main__":
    run_classification()