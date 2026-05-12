import streamlit as st
import pandas as pd
import os

BASE_DIR = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
LOG_FILE = os.path.join(BASE_DIR, "logs", "predictions_log.csv")

st.title("🧾 Add Ground Truth (Feedback)")

# Check if file exists
if not os.path.exists(LOG_FILE):
    st.warning("No log file found. Please make predictions first.")
    st.stop()

df = pd.read_csv(LOG_FILE)

# Check if empty
if df.empty:
    st.warning("No predictions logged yet. Go to Prediction page first.")
    st.stop()

st.write("Recent Predictions:")
st.dataframe(df.tail(10))

# Safe index selection
index = st.number_input(
    "Select row index to update",
    min_value=0,
    max_value=len(df) - 1,
    value=len(df) - 1
)

actual_quality = st.selectbox("Actual Quality", ["Fresh", "Spoiling", "Spoiled"])
actual_shelf = st.number_input("Actual Shelf Life (hours)", value=0.0)

if st.button("Update"):
    df.loc[index, "actual_quality"] = actual_quality
    df.loc[index, "actual_shelf_life"] = actual_shelf

    df.to_csv(LOG_FILE, index=False)

    st.success("Updated successfully ✅")