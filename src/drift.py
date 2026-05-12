import pandas as pd
from scipy.stats import ks_2samp


def detect_drift(train_df, live_df, threshold=0.05):
    drift_report = {}

    for col in ["pH", "temperature"]:
        stat, p_value = ks_2samp(train_df[col], live_df[col])

        drift_report[col] = {
            "p_value": p_value,
            "drift": p_value < threshold
        }

    return drift_report


if __name__ == "__main__":
    train = pd.read_csv("data/processed/train_reference.csv")
    live = pd.read_csv("logs/predictions_log.csv")

    report = detect_drift(train, live)
    print(report)