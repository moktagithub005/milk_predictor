import streamlit as st
import os
import json
import pandas as pd

BASE_DIR = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
LOG_FILE = os.path.join(BASE_DIR, "logs", "predictions_log.csv")
MODEL_DIR = os.path.join(BASE_DIR, "models")

st.title("📊 Dashboard")

st.write("A quick overview of model status and recent prediction activity.")

# Recent predictions
if os.path.exists(LOG_FILE):
    df = pd.read_csv(LOG_FILE)
    if not df.empty:
        st.subheader("Recent Predictions")
        st.dataframe(df.tail(10))
        st.write(f"Total predictions logged: **{len(df)}**")
    else:
        st.info("No predictions logged yet. Use the Prediction page to create entries.")
else:
    st.warning("No prediction log found yet. Make a prediction first.")

# Model status
metrics = []
if os.path.isdir(MODEL_DIR):
    for version in sorted(os.listdir(MODEL_DIR)):
        metrics_path = os.path.join(MODEL_DIR, version, "metrics.json")
        if os.path.exists(metrics_path):
            with open(metrics_path) as f:
                metrics.append({"model": version, **json.load(f)})

if metrics:
    metrics_df = pd.DataFrame(metrics)
    st.subheader("Model Metrics")
    st.dataframe(metrics_df)
    best_model = metrics_df.loc[metrics_df["mae"].idxmin()]
    st.success(f"🏆 Best model by MAE: {best_model['model']}")
else:
    st.info("No model metrics available yet. Train or add models under the models/ directory.")
