import pandas as pd

def clean_dataset(file_path="data/data.csv"):
    df = pd.read_csv(file_path)

    df = df.rename(columns={
        "Study Hours": "study_hours",
        "Sleep Hours": "sleep_hours",
        "Attendance": "attendance",
        "Grades": "grades"
    })

    # Create pass/fail column
    df["pass_fail"] = (df["grades"] >= 40).astype(int)
    # Export cleaned dataset for Power BI
    df.to_csv("data/student_performance_cleaned.csv", index=False)

    return df

if __name__ == "__main__":
    cleaned_df = clean_dataset()
    print(cleaned_df.head())


