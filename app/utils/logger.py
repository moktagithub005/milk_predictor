import pandas as pd
import os
from datetime import datetime

BASE_DIR = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
LOG_DIR = os.path.join(BASE_DIR, "logs")
LOG_FILE = os.path.join(LOG_DIR, "predictions_log.csv")

COLUMNS = [
    "timestamp",
    "pH",
    "temperature",
    "predicted_quality",
    "predicted_shelf_life",
    "actual_quality",
    "actual_shelf_life",
    "model_version"
]


def log_prediction(input_data, output_data):
    log_entry = {
        "timestamp": datetime.now(),
        "pH": input_data[0],
        "temperature": input_data[1],
        "predicted_quality": output_data["quality"],
        "predicted_shelf_life": output_data["shelf_life_hours"],
        "actual_quality": None,
        "actual_shelf_life": None,
        "model_version": output_data.get("model_used", "unknown")
    }

    df = pd.DataFrame([log_entry])

    # Ensure consistent columns
    df = df[COLUMNS]

    os.makedirs(LOG_DIR, exist_ok=True)
    if os.path.exists(LOG_FILE):
        df.to_csv(LOG_FILE, mode="a", header=False, index=False)
    else:
        df.to_csv(LOG_FILE, index=False)
