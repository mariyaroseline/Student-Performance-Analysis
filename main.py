from src.data_cleaning import clean_dataset
from src.db_connection import get_connection
from src.eda import run_eda
from src.regression import run_regression
from src.classification import run_classification


def main():
    
    # Clean dataset
    df = clean_dataset()

    # Connect to MySQL
    conn = get_connection()
    cursor = conn.cursor()

    # Recreate table
    cursor.execute("DROP TABLE IF EXISTS performance")
    cursor.execute("""
        CREATE TABLE performance (
            study_hours FLOAT,
            sleep_hours FLOAT,
            attendance FLOAT,
            grades FLOAT,
            pass_fail INT
        )
    """)

    # Insert cleaned data
    for _, row in df.iterrows():
        cursor.execute("""
            INSERT INTO performance (study_hours, sleep_hours, attendance, grades, pass_fail)
            VALUES (%s, %s, %s, %s, %s)
        """, tuple(row))

    conn.commit()
    cursor.close()
    conn.close()

    print("Data cleaned and stored in MySQL successfully!")

    # Run EDA
    print("\n--- Running EDA ---")
    run_eda()

    # Run Regression
    print("\n--- Running Regression ---")
    run_regression()

    # Run Classification
    print("\n--- Running Classification ---")
    run_classification()


if __name__ == "__main__":
    main()