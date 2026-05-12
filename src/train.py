import pandas as pd
import os
import json
import joblib

from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier, RandomForestRegressor
from sklearn.metrics import accuracy_score, f1_score, mean_absolute_error

from data_cleaning import load_and_clean_data


def train_v1():
    df = load_and_clean_data()

    # Fix labels
    df["quality"] = df["quality"].replace({
        "Warning": "Spoiling"
    })

    # Features
    X = df[["pH", "temperature"]]

    # Targets
    y_class = df["quality"]
    y_reg = df["shelf_life_hours"]

    # Split
    X_train, X_test, y_class_train, y_class_test, y_reg_train, y_reg_test = train_test_split(
        X, y_class, y_reg, test_size=0.2, random_state=42
    )

    # -------------------------
    # Classification Model
    # -------------------------
    clf = RandomForestClassifier(n_estimators=100)
    clf.fit(X_train, y_class_train)

    y_pred_class = clf.predict(X_test)

    acc = accuracy_score(y_class_test, y_pred_class)
    f1 = f1_score(y_class_test, y_pred_class, average="weighted")

    # -------------------------
    # Regression Model
    # -------------------------
    reg = RandomForestRegressor(n_estimators=100)
    reg.fit(X_train, y_reg_train)

    y_pred_reg = reg.predict(X_test)

    mae = mean_absolute_error(y_reg_test, y_pred_reg)

    # -------------------------
    # Save Model (VERSIONING)
    # -------------------------
    os.makedirs("models/v1", exist_ok=True)

    joblib.dump(clf, "models/v1/classifier.pkl")
    joblib.dump(reg, "models/v1/regressor.pkl")

    metrics = {
        "accuracy": acc,
        "f1_score": f1,
        "mae": mae
    }

    with open("models/v1/metrics.json", "w") as f:
        json.dump(metrics, f, indent=4)

    print("\n✅ Model v1 trained & saved!")
    print(metrics)
    # Save reference data for drift
    X_train.to_csv("data/processed/train_reference.csv", index=False)

if __name__ == "__main__":
    train_v1()

#