import streamlit as st
import pickle
import numpy as np

loaded_model_heart = pickle.load(open("E:\ProjectPractice\Disease Prediction ML\disease_prediction_models\heart_trained_model.sav", "rb"))
loaded_model_diabetes = pickle.load(open("E:\ProjectPractice\Disease Prediction ML\disease_prediction_models\diabetes_trained_model.sav", "rb"))
loaded_model_parkinsons = pickle.load(open("E:\ProjectPractice\Disease Prediction ML\disease_prediction_models\parkinsons_trained_model.sav", "rb"))

# App title
st.title("Medical Condition Prediction App")

# Sidebar menu
option = st.sidebar.selectbox("Choose Prediction Model", ["Heart Disease", "Diabetes", "Parkinson's"])

# Heart Disease Form
if option == "Heart Disease":
    st.subheader("Heart Disease Prediction")
    age = st.number_input("Age")
    sex = st.selectbox("Sex", [0, 1])
    cp = st.number_input("Chest Pain Type")
    trestbps = st.number_input("Resting Blood Pressure")
    chol = st.number_input("Serum Cholestoral")
    fbs = st.selectbox("Fasting Blood Sugar > 120 mg/dl", [0, 1])
    restecg = st.number_input("Resting ECG")
    thalach = st.number_input("Max Heart Rate Achieved")
    exang = st.selectbox("Exercise Induced Angina", [0, 1])
    oldpeak = st.number_input("Depression Induced w.r.t Rest")
    slope = st.number_input("Slope of the peak exercise")
    ca = st.number_input("Number of Major Vessels coloured by Fluoroscopy")
    thal = st.number_input("Values : 0 = normal; 1 = fixed defect; 2 = reversable defect")
    
    # Add remaining inputs as per your model
    
    if st.button("Predict Heart Disease"):
        input_data = np.array([[age, sex, cp, trestbps, chol, fbs, restecg, thalach, exang, oldpeak, slope, ca, thal]])
        prediction = loaded_model_heart.predict(input_data)
        st.success("Prediction: " + ("Positive" if prediction[0] == 1 else "Negative"))

# Diabetes Form
elif option == "Diabetes":
    st.subheader("Diabetes Prediction")
    pregnancies = st.number_input("Pregnancies")
    glucose = st.number_input("Glucose")
    blood_pressure = st.number_input("Blood Pressure")
    skin_thickness = st.number_input("Skin Thickness")
    insulin = st.number_input("Insulin")
    bmi = st.number_input("BMI")
    dpf = st.number_input("Diabetes Pedigree Function")
    age = st.number_input("Age")

    if st.button("Predict Diabetes"):
        input_data = np.array([[pregnancies, glucose, blood_pressure, skin_thickness, insulin, bmi, dpf, age]])
        prediction = loaded_model_diabetes.predict(input_data)
        st.success("Prediction: " + ("Positive" if prediction[0] == 1 else "Negative"))

# Parkinson's Form
elif option == "Parkinson's":
    st.subheader("Parkinson's Disease Prediction")
    fo = st.number_input("MDVP:Fo(Hz)")
    fhi = st.number_input("MDVP:Fhi(Hz)")
    flo = st.number_input("MDVP:Flo(Hz)")
    jitter_percent = st.number_input("MDVP:Jitter(%)")
    jitter_abs = st.number_input("MDVP:Jitter(Abs)")
    rap = st.number_input("MDVP:RAP")
    ppq = st.number_input("MDVP:PPQ")
    ddp = st.number_input("Jitter:DDP")
    shimmer = st.number_input("MDVP:Shimmer")
    shimmer_db = st.number_input("MDVP:Shimmer(dB)")
    apq3 = st.number_input("Shimmer:APQ3")
    apq5 = st.number_input("Shimmer:APQ5")
    apq = st.number_input("MDVP:APQ")
    dda = st.number_input("Shimmer:DDA")
    nhr = st.number_input("NHR")
    hnr = st.number_input("HNR")
    rpde = st.number_input("RPDE")
    dfa = st.number_input("DFA")
    spread1 = st.number_input("spread1")
    spread2 = st.number_input("spread2")
    d2 = st.number_input("D2")
    ppe = st.number_input("PPE")
    
    # Add all required inputs based on your model
    
    if st.button("Predict Parkinson's"):
        input_data = np.array([[fo, fhi, flo, jitter_percent, jitter_abs, rap, ppq, ddp, shimmer, shimmer_db, apq3, apq5, apq, dda, nhr, hnr, rpde, dfa, spread1, spread2, d2, ppe]])
        prediction = loaded_model_parkinsons.predict(input_data)
        st.success("Prediction: " + ("Positive" if prediction[0] == 1 else "Negative"))