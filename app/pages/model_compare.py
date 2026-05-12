import streamlit as st
import json
import os
import pandas as pd

BASE_DIR = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
MODEL_DIR = os.path.join(BASE_DIR, "models")

st.title("📊 Model Comparison Dashboard")


def load_metrics():
    data = []

    for version in os.listdir(MODEL_DIR):
        path = os.path.join(MODEL_DIR, version, "metrics.json")

        if os.path.exists(path):
            with open(path) as f:
                metrics = json.load(f)

                metrics["model"] = version
                data.append(metrics)

    return pd.DataFrame(data)


df = load_metrics()

if df.empty:
    st.warning("No models found")
else:
    st.subheader("Model Metrics")
    st.dataframe(df)

    # Best model selection (based on MAE)
    best_model = df.loc[df["mae"].idxmin()]

    st.subheader("🏆 Best Model (Based on MAE)")
    st.success(f"{best_model['model']} is best model")

    # Visualization
    st.subheader("📈 MAE Comparison")
    st.bar_chart(df.set_index("model")["mae"])