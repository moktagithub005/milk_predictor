import os
import sys

import streamlit as st

ROOT_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
if ROOT_DIR not in sys.path:
    sys.path.insert(0, ROOT_DIR)

from app.utils.predict import predict
from app.utils.logger import log_prediction

st.set_page_config(page_title="Milk Quality AI", layout="centered")

# -----------------------------

# Sidebar Navigation

# -----------------------------

st.sidebar.title("Navigation")
page = st.sidebar.radio(
    "Go to",
    ["Prediction", "Dashboard", "Model Comparison", "Feedback", "Performance"]
)

# -----------------------------

# PAGE 1 → Prediction

# -----------------------------

if page == "Prediction":
    st.title("🥛 Milk Quality & Shelf Life Predictor")

    st.write("Enter sensor values:")

    # Inputs
    pH = st.number_input("pH", value=6.7)
    temperature = st.number_input("Temperature (°C)", value=5.0)
    turbidity = st.number_input("Turbidity (NTU)", value=98.0)
    conductivity = st.number_input("Conductivity / TDS (ppm)", value=610.0)

    st.markdown(
        "Milk is considered non-adulterated when turbidity is between 98 and 100 NTU "
        "and TDS is between 610 and 620 ppm."
    )

    def is_adulterated(turbidity_value, conductivity_value):
        return not (98.0 <= turbidity_value <= 100.0 and 610.0 <= conductivity_value <= 620.0)

    # Predict
    if st.button("Predict"):
        input_data = [pH, temperature]

        if is_adulterated(turbidity, conductivity):
            result = {
                "model_used": "N/A",
                "quality": "Adulterated",
                "shelf_life_hours": None
            }

            log_prediction(input_data, result)

            st.subheader("Adulteration Check")
            st.error("⚠️ Milk appears adulterated based on turbidity / TDS values.")
            st.write(f"Turbidity: **{turbidity} NTU**")
            st.write(f"Conductivity / TDS: **{conductivity} ppm**")
            st.info("Shelf life prediction is skipped for adulterated milk.")
        else:
            result = predict(input_data)

            # Log prediction
            log_prediction(input_data, result)

            # Output
            st.subheader("Prediction Result")
            st.write(f"Model Used: **{result['model_used']}**")
            st.write(f"Quality: **{result['quality']}**")
            st.write(f"Shelf Life: **{result['shelf_life_hours']} hours**")

            # Alerts
            if result["quality"] == "Spoiled":
                st.error("⚠️ Milk is Spoiled!")
            elif result["quality"] == "Spoiling":
                st.warning("⚠️ Milk is getting spoiled soon!")
            else:
                st.success("✅ Milk is Fresh")


# -----------------------------

# PAGE 2 → Dashboard

# -----------------------------

elif page == "Dashboard":
    from app.pages.dashboard import *

# -----------------------------

# PAGE 3 → Model Comparison

# -----------------------------

elif page == "Model Comparison":
   from app.pages.model_compare import *

# -----------------------------

# PAGE 3 → Feedback System

# -----------------------------

elif page == "Feedback":
  from app.pages.feedback import *

elif page == "Performance":
    from app.pages.performance import *