# ✈️ Jet Engine Predictive Maintenance Pipeline

This project is an end-to-end machine learning pipeline that predicts the Remaining Useful Life (RUL) of turbofan jet engines based on raw NASA sensor telemetry.

## 🚀 Features
* **Machine Learning Model:** Utilizes a trained Random Forest Regressor to analyze 24 parameters of engine data.
* **Interactive UI:** Built with Streamlit to allow users to easily drag-and-drop raw CSV telemetry files.
* **Business Logic Integration:** Translates raw cycle predictions into actionable maintenance alerts:
  * 🟢 **GREEN:** > 50 cycles (Healthy)
  * 🟡 **YELLOW:** 21 - 50 cycles (Schedule Maintenance)
  * 🔴 **RED:** ≤ 20 cycles (Critical - Ground Immediately)

## 🛠️ How to Use
1. Access the web app.
2. Drag and drop a CSV file containing the 24 columns of engine sensor data.
3. The AI will instantly predict the remaining flights and issue a maintenance directive.