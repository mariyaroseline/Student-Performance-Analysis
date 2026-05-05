import os
import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt
from src.db_connection import get_connection


def run_eda():

    # Load data from database
    conn = get_connection()
    query = "SELECT * FROM performance"
    df = pd.read_sql(query, conn)
    conn.close()

    # Display summary statistics
    print("Dataset Summary:\n", df.describe())

    # Create directory for plots
    os.makedirs("plots", exist_ok=True)

    # Correlation heatmap
    plt.figure(figsize=(8, 6))
    sns.heatmap(df.corr(), annot=True, cmap="coolwarm")
    plt.title("Correlation Heatmap")
    plt.tight_layout()
    plt.savefig("plots/correlation_heatmap.png")
    plt.close()

    # Pairplot
    pairplot = sns.pairplot(
        df,
        vars=["study_hours", "sleep_hours", "attendance", "grades"],
        hue="pass_fail"
    )
    pairplot.savefig("plots/pairplot.png")
    plt.close()

    print("EDA completed and plots saved!")


if __name__ == "__main__":
    run_eda()
