import streamlit as st
import requests

st.set_page_config(page_title="Online Shopper Purchase Predictor", layout="centered")
st.title("🛒 Online Shopper Purchase Prediction")
st.write("Fill in session features and click **Predict**. The app calls your FastAPI `/predict` endpoint.")



st.subheader("Session Inputs")

col1, col2 = st.columns(2)

with col1:
    Administrative = st.number_input("Administrative", min_value=0, max_value=500, value=0)
    Administrative_Duration = st.number_input("Administrative_Duration", min_value=0.0, value=0.0)
    Informational = st.number_input("Informational", min_value=0, max_value=500, value=0)
    Informational_Duration = st.number_input("Informational_Duration", min_value=0.0, value=0.0)
    ProductRelated = st.number_input("ProductRelated", min_value=0, max_value=5000, value=1)
    ProductRelated_Duration = st.number_input("ProductRelated_Duration", min_value=0.0, value=0.0)

with col2:
    BounceRates = st.number_input("BounceRates", min_value=0.0, max_value=1.0, value=0.02)
    ExitRates = st.number_input("ExitRates", min_value=0.0, max_value=1.0, value=0.05)
    PageValues = st.number_input("PageValues", min_value=0.0, value=0.0)
    SpecialDay = st.number_input("SpecialDay", min_value=0.0, max_value=1.0, value=0.0)

Month = st.selectbox("Month", ["Jan","Feb","Mar","Apr","May","June","Jul","Aug","Sep","Oct","Nov","Dec"])
OperatingSystems = st.number_input("OperatingSystems", min_value=0, max_value=50, value=3)
Browser = st.number_input("Browser", min_value=0, max_value=100, value=2)
Region = st.number_input("Region", min_value=0, max_value=20, value=1)
TrafficType = st.number_input("TrafficType", min_value=0, max_value=200, value=4)
VisitorType = st.selectbox("VisitorType", ["Returning_Visitor", "New_Visitor", "Other"])
Weekend = st.checkbox("Weekend", value=False)

payload = {
    "Administrative": int(Administrative),
    "Administrative_Duration": float(Administrative_Duration),
    "Informational": int(Informational),
    "Informational_Duration": float(Informational_Duration),
    "ProductRelated": int(ProductRelated),
    "ProductRelated_Duration": float(ProductRelated_Duration),
    "BounceRates": float(BounceRates),
    "ExitRates": float(ExitRates),
    "PageValues": float(PageValues),
    "SpecialDay": float(SpecialDay),
    "Month": Month,
    "OperatingSystems": int(OperatingSystems),
    "Browser": int(Browser),
    "Region": int(Region),
    "TrafficType": int(TrafficType),
    "VisitorType": VisitorType,
    "Weekend": bool(Weekend),
}

if st.button("Predict ✅"):
    try:
        r = requests.post(api_url, json=payload, timeout=30)
        r.raise_for_status()
        result = r.json()

        st.success("Prediction complete!")
        st.json(result)

        if "RevenuePrediction" in result:
            if result["RevenuePrediction"] == 1:
                st.markdown("### ✅ Predicted: **Purchase (Revenue=True)**")
            else:
                st.markdown("### ❌ Predicted: **No Purchase (Revenue=False)**")

    except requests.exceptions.RequestException as e:
        st.error("API request failed.")
        st.write(e)
        st.write("Tips:")
        st.write("- Make sure FastAPI is running (local: http://localhost:8000/docs)")
        st.write("- Ensure your URL ends with /predict")
