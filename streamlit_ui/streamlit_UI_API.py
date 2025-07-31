import streamlit as st
import requests

# Page config
st.set_page_config(page_title="Multi-Disease Prediction App", layout="centered")

# Sidebar
with st.sidebar:
    st.image("https://cdn-icons-png.flaticon.com/512/7627/7627495.png", width=100)
    st.title("🧠 Health Predictor")
    disease = st.selectbox("Choose Disease", ["--Select--", "Diabetes", "Heart Disease", "Parkinson's"])
    st.markdown("---")
    st.markdown("💡 Powered by Machine Learning")
    st.markdown("📍 FastAPI + Streamlit")
    st.markdown("A begineer ML project by Swapnil Khot")

# Main header
st.markdown(f"<h2 style='text-align: center; color: teal;'>{disease} Prediction</h2>", unsafe_allow_html=True)
# st.write("Fill in the required medical information and click **Predict** to get results.")

api_url = "http://localhost:8000/predict"

# Layout using columns
col1, col2 = st.columns(2)

if disease == "--Select--" :
    st.write("Select any of the disease from the dropdown, enter derails and click **Predict** to get results.")

if disease == "Diabetes":
    st.write("Fill in the required medical information and click **Predict** to get results.")
    with col1:
        pregnancies = st.number_input("Pregnancies", min_value=0.0)
        glucose = st.number_input("Glucose", min_value=0.0)
        blood_pressure = st.number_input("Blood Pressure", min_value=0.0)
        skin_thickness = st.number_input("Skin Thickness", min_value=0.0)
    with col2:
        insulin = st.number_input("Insulin", min_value=0.0)
        bmi = st.number_input("BMI", min_value=0.0)
        dpf = st.number_input("Diabetes Pedigree Function", min_value=0.0)
        age = st.number_input("Age", min_value=0.0)

    if st.button("🔍 Predict Diabetes"):
        payload = {
            "pregnancies": pregnancies, "glucose": glucose, "blood_pressure": blood_pressure,
            "skin_thickness": skin_thickness, "insulin": insulin, "bmi": bmi, "dpf": dpf, "age": age
        }
        res = requests.post(f"{api_url}/diabetes", json=payload)
        prediction = res.json().get("prediction", 0)
        st.success(f"🩺 Prediction: {'Positive' if prediction else 'Negative'}")

elif disease == "Heart Disease":
    st.write("Fill in the required medical information and click **Predict** to get results.")
    with col1:
        age = st.number_input("Age", min_value=0.0)
        sex = st.selectbox("Sex", [0, 1])
        cp = st.number_input("Chest Pain Type", min_value=0.0)
        trestbps = st.number_input("Resting BP", min_value=0.0)
        chol = st.number_input("Cholesterol", min_value=0.0)
        fbs = st.selectbox("Fasting Blood Sugar > 120?", [0, 1])
    with col2:
        restecg = st.number_input("Resting ECG", min_value=0.0)
        thalach = st.number_input("Max Heart Rate", min_value=0.0)
        exang = st.selectbox("Exercise Induced Angina", [0, 1])
        oldpeak = st.number_input("Oldpeak", min_value=0.0)
        slope = st.number_input("Slope", min_value=0.0)
        ca = st.number_input("Major Vessels Colored", min_value=0.0)
        thal = st.number_input("Thal", min_value=0.0)

    if st.button("🔍 Predict Heart Disease"):
        st.write("Fill in the required medical information and click **Predict** to get results.")
        payload = {
            "age": age, "sex": sex, "cp": cp, "trestbps": trestbps, "chol": chol, "fbs": fbs,
            "restecg": restecg, "thalach": thalach, "exang": exang, "oldpeak": oldpeak,
            "slope": slope, "ca": ca, "thal": thal
        }
        res = requests.post(f"{api_url}/heart", json=payload)
        prediction = res.json().get("prediction", 0)
        st.success(f"🫀 Prediction: {'Positive' if prediction else 'Negative'}")

elif disease == "Parkinson's":
    col1, col2 = st.columns(2)
    with col1:
        fo = st.number_input("MDVP:Fo(Hz)")
        fhi = st.number_input("MDVP:Fhi(Hz)")
        flo = st.number_input("MDVP:Flo(Hz)")
        jitter_percent = st.number_input("Jitter (%)")
        jitter_abs = st.number_input("Jitter Abs")
        rap = st.number_input("RAP")
        ppq = st.number_input("PPQ")
        ddp = st.number_input("DDP")
        shimmer = st.number_input("Shimmer")
        shimmer_db = st.number_input("Shimmer (dB)")
        apq3 = st.number_input("APQ3")
    with col2:
        apq5 = st.number_input("APQ5")
        apq = st.number_input("APQ")
        dda = st.number_input("DDA")
        nhr = st.number_input("NHR")
        hnr = st.number_input("HNR")
        rpde = st.number_input("RPDE")
        dfa = st.number_input("DFA")
        spread1 = st.number_input("Spread1")
        spread2 = st.number_input("Spread2")
        d2 = st.number_input("D2")
        ppe = st.number_input("PPE")

    if st.button("🔍 Predict Parkinson's"):
        payload = {
            "fo": fo, "fhi": fhi, "flo": flo, "jitter_percent": jitter_percent,
            "jitter_abs": jitter_abs, "rap": rap, "ppq": ppq, "ddp": ddp, "shimmer": shimmer,
            "shimmer_db": shimmer_db, "apq3": apq3, "apq5": apq5, "apq": apq, "dda": dda,
            "nhr": nhr, "hnr": hnr, "rpde": rpde, "dfa": dfa, "spread1": spread1,
            "spread2": spread2, "d2": d2, "ppe": ppe
        }
        res = requests.post(f"{api_url}/parkinsons", json=payload)
        prediction = res.json().get("prediction", 0)
        st.success(f"🧠 Prediction: {'Positive' if prediction else 'Negative'}")

# Optional footer
st.markdown("""
---
<center>
Made with ❤️ using FastAPI and Streamlit  
</center>
""", unsafe_allow_html=True)
