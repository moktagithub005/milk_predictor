import pandas as pd
import os
import json
import joblib

from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier, RandomForestRegressor
from sklearn.ensemble import GradientBoostingClassifier, GradientBoostingRegressor

from sklearn.metrics import accuracy_score, f1_score, mean_absolute_error

from data_cleaning import load_and_clean_data


def train_model(version, clf_model, reg_model):
    df = load_and_clean_data()

    df["quality"] = df["quality"].replace({"Warning": "Spoiling"})

    X = df[["pH", "temperature"]]
    y_class = df["quality"]
    y_reg = df["shelf_life_hours"]

    X_train, X_test, y_class_train, y_class_test, y_reg_train, y_reg_test = train_test_split(
        X, y_class, y_reg, test_size=0.2, random_state=42
    )

    # Train
    clf_model.fit(X_train, y_class_train)
    reg_model.fit(X_train, y_reg_train)

    # Predict
    y_pred_class = clf_model.predict(X_test)
    y_pred_reg = reg_model.predict(X_test)

    # Metrics
    metrics = {
        "accuracy": accuracy_score(y_class_test, y_pred_class),
        "f1_score": f1_score(y_class_test, y_pred_class, average="weighted"),
        "mae": mean_absolute_error(y_reg_test, y_pred_reg)
    }

    # Save
    path = f"models/{version}"
    os.makedirs(path, exist_ok=True)

    joblib.dump(clf_model, f"{path}/classifier.pkl")
    joblib.dump(reg_model, f"{path}/regressor.pkl")

    with open(f"{path}/metrics.json", "w") as f:
        json.dump(metrics, f, indent=4)

    print(f"\n✅ {version} trained")
    print(metrics)


if __name__ == "__main__":

    # v2 → stronger Random Forest
    train_model(
        "v2",
        RandomForestClassifier(n_estimators=300, max_depth=10),
        RandomForestRegressor(n_estimators=300, max_depth=10)
    )

    # v3 → Gradient Boosting
    train_model(
        "v3",
        GradientBoostingClassifier(),
        GradientBoostingRegressor()
    )