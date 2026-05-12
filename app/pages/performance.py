import streamlit as st
import pandas as pd
import numpy as np
import os

BASE_DIR = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
LOG_FILE = os.path.join(BASE_DIR, "logs", "predictions_log.csv")

st.title("📊 Real-World Model Performance")

# Check file
if not os.path.exists(LOG_FILE):
    st.warning("No log data found")
    st.stop()

df = pd.read_csv(LOG_FILE)

# Remove rows without ground truth
df = df.dropna(subset=["actual_quality", "actual_shelf_life"])

if df.empty:
    st.warning("No ground truth data yet. Please add feedback.")
    st.stop()


# -----------------------------
# Compute Metrics Per Model
# -----------------------------
results = []

for model in df["model_version"].unique():
    model_df = df[df["model_version"] == model]

    # Accuracy
    acc = np.mean(model_df["predicted_quality"] == model_df["actual_quality"])

    # MAE
    mae = np.mean(
        np.abs(model_df["predicted_shelf_life"] - model_df["actual_shelf_life"])
    )

    results.append({
        "model": model,
        "real_accuracy": round(acc, 3),
        "real_mae": round(mae, 3),
        "samples": len(model_df)
    })


result_df = pd.DataFrame(results)

st.subheader("📋 Model Leaderboard")
st.dataframe(result_df)

# -----------------------------
# Best Model
# -----------------------------
best_model = result_df.loc[result_df["real_mae"].idxmin()]

st.subheader("🏆 Best Model (Real Data)")
st.success(f"{best_model['model']} is best based on real MAE")

# -----------------------------
# Charts
# -----------------------------
st.subheader("📈 Accuracy Comparison")
st.bar_chart(result_df.set_index("model")["real_accuracy"])

st.subheader("📉 MAE Comparison")
st.bar_chart(result_df.set_index("model")["real_mae"])