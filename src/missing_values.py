
import pandas as pd


def analyze_missing_values(df):

    print("-------missing value analysis -------")

    missing_count = df.isnull().sum()

    missing_percentage = (missing_count / len(df)) * 100

    report = pd.DataFrame({
        "Missing Count": missing_count,
        "Missing Percentage": missing_percentage
    })

    print(report)

    print("------------------------------------------------------")

    return report
