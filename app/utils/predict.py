import joblib
import os
import json
import pandas as pd

BASE_DIR = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
MODEL_DIR = os.path.join(BASE_DIR, "models")


def get_best_model():
    best_model = None
    best_mae = float("inf")

    for version in os.listdir(MODEL_DIR):
        metrics_path = os.path.join(MODEL_DIR, version, "metrics.json")

        if os.path.exists(metrics_path):
            with open(metrics_path) as f:
                metrics = json.load(f)

                if metrics["mae"] < best_mae:
                    best_mae = metrics["mae"]
                    best_model = version

    return best_model


def load_models(version):
    path = os.path.join(MODEL_DIR, version)

    clf = joblib.load(os.path.join(path, "classifier.pkl"))
    reg = joblib.load(os.path.join(path, "regressor.pkl"))

    return clf, reg


def predict(data):
    df = pd.DataFrame([data], columns=["pH", "temperature"])

    # 🔥 AUTO SELECT BEST MODEL
    best_version = get_best_model()

    clf, reg = load_models(best_version)

    quality = clf.predict(df)[0]

    if quality in ["Fresh", "Spoiling"]:
        shelf_life = reg.predict(df)[0]
    else:
        shelf_life = 0

    return {
        "model_used": best_version,
        "quality": quality,
        "shelf_life_hours": round(float(shelf_life), 2)
    }