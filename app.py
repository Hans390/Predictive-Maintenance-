import streamlit as st
import pandas as pd
import joblib

st.title("Jet Engine Predictive Maintenance")
st.write("Upload raw engine sensor telemetry to predict Remaining Useful Life (RUL).")

# Wake up the brain (Load the model)
@st.cache_resource
def load_model():
    return joblib.load('sensor_model.pkl')

model = load_model()

# Create the Drop Zone
uploaded_file = st.file_uploader("Upload Engine Sensor Data (CSV)", type=["csv"])

if uploaded_file is not None:
    # Format the input
    input_data = pd.read_csv(uploaded_file)
    st.write("Raw Telemetry Acquired:")
    st.dataframe(input_data.tail(1)) 
    
    # The Trigger (The Math)
    latest_reading = input_data.tail(1)
    prediction = model.predict(latest_reading)
    rul = int(prediction[0]) 
    
    st.subheader("AI Prediction")
    st.write(f"**Remaining Useful Life:** {rul} flights")

    # Applying the Paint (Phase 6 Business Logic)
    if rul > 50:
        st.success("🟢 STATUS: GREEN (Healthy) - Standard flight operations approved.")
    elif 21 <= rul <= 50:
        st.warning("🟡 STATUS: YELLOW (Warning) - Schedule routine shop visit.")
    else:
        st.error("🔴 STATUS: RED (Critical) - Ground asset immediately for hardware inspection.")