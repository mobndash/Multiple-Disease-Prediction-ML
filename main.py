from fastapi import FastAPI
from pydantic import BaseModel
import numpy as np
import pickle

# Load models
model_heart = pickle.load(open("E:\ProjectPractice\Disease Prediction ML\disease_prediction_models\heart_trained_model.sav", "rb"))
model_diabetes = pickle.load(open("E:\ProjectPractice\Disease Prediction ML\disease_prediction_models\diabetes_trained_model.sav", "rb"))
model_parkinsons = pickle.load(open("E:\ProjectPractice\Disease Prediction ML\disease_prediction_models\parkinsons_trained_model.sav", "rb"))

app = FastAPI()

# Input schemas
class HeartInput(BaseModel):
    age: float
    sex: int
    cp: float
    trestbps: float
    chol: float
    fbs: int
    restecg: float
    thalach: float
    exang: int
    oldpeak: float
    slope: float
    ca: float
    thal: float

class DiabetesInput(BaseModel):
    pregnancies: float
    glucose: float
    blood_pressure: float
    skin_thickness: float
    insulin: float
    bmi: float
    dpf: float  # Diabetes Pedigree Function
    age: float

class ParkinsonsInput(BaseModel):
    fo: float  # MDVP:Fo(Hz)
    fhi: float  # MDVP:Fhi(Hz)
    flo: float  # MDVP:Flo(Hz)
    jitter_percent: float  # MDVP:Jitter(%)
    jitter_abs: float  # MDVP:Jitter(Abs)
    rap: float  # MDVP:RAP
    ppq: float  # MDVP:PPQ
    ddp: float  # Jitter:DDP
    shimmer: float  # MDVP:Shimmer
    shimmer_db: float  # MDVP:Shimmer(dB)
    apq3: float  # Shimmer:APQ3
    apq5: float  # Shimmer:APQ5
    apq: float  # MDVP:APQ
    dda: float  # Shimmer:DDA
    nhr: float  # NHR
    hnr: float  # HNR
    rpde: float  # RPDE
    dfa: float  # DFA
    spread1: float
    spread2: float
    d2: float
    ppe: float  # PPE

@app.get("/")
def read_root():
    return {"message": "Welcome to the Multi-Disease Prediction app!"}

@app.post("/predict/heart")
def predict_heart(data: HeartInput):
    input_data = np.array([[data.age, data.sex, data.cp, data.trestbps, data.chol, data.fbs,
                            data.restecg, data.thalach, data.exang, data.oldpeak, data.slope, data.ca, data.thal]])
    prediction = model_heart.predict(input_data)
    return {"prediction": int(prediction[0])}

@app.post("/predict/diabetes")
def predict_diabetes(data: DiabetesInput):
    features = np.array([[data.pregnancies, data.glucose, data.blood_pressure,
                          data.skin_thickness, data.insulin, data.bmi,
                          data.dpf, data.age]])
    prediction = model_diabetes.predict(features)[0]
    return {"prediction": int(prediction)}

@app.post("/predict/parkinsons")
def predict_parkinsons(data: ParkinsonsInput):
    features = np.array([[data.fo, data.fhi, data.flo, data.jitter_percent, data.jitter_abs,
                          data.rap, data.ppq, data.ddp, data.shimmer, data.shimmer_db,
                          data.apq3, data.apq5, data.apq, data.dda, data.nhr, data.hnr,
                          data.rpde, data.dfa, data.spread1, data.spread2, data.d2, data.ppe]])
    prediction = model_parkinsons.predict(features)[0]
    return {"prediction": int(prediction)}