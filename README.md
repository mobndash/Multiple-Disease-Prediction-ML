# 🧠 Multiple Disease Prediction ML App

This project predicts **Diabetes**, **Heart Disease**, and **Parkinson’s Disease** using trained machine learning models. It offers:

- ✅ A **FastAPI** backend to serve predictions via REST API  
- ✅ Two **Streamlit** frontends:
  - `streamlit_UI.py` — directly loads models and predicts
  - `streamlit_UI_API.py` — sends data to the FastAPI backend for prediction

---

## 📁 Project Structure
```
DISEASE PREDICTION ML/
├─ disease_prediction_models/
│  ├─ diabetes_prediction.ipynb
│  ├─ heart_prediction.ipynb
│  ├─ parkinsons_prediction.ipynb
├─ dataset/
│  ├─ heart.csv
│  ├─ parkinsons.csv
│  ├─ diabetes.csv
├─ load_ml_models/
│  ├─ models_load.ipynb
├─ streamlit_ui/
│  ├─ streamlit_UI_API.py
│  ├─ streamlit_UI.py
main.py
```

## 📡 Tech stack learned and implemented
- Pandas
- Numpy
- Matplotlib
- Seaborn
- Scikit-learn
- Xgboost
- Lightgbm
- Streamlit
- Fastapi
- Uvicorn

## 📡 FAST API Endpoints

| Endpoint              | Purpose                   |
| --------------------- | ---------------------     |
| `/predict/heart`      | Predict heart disease     |
| `/predict/diabetes`   | Predict diabetes          |
| `/predict/parkinsons` | Predict Parkinson’s       |

## 📁 Machine Learning Algorithms Evaluated (below example for parkinsons disease prediction)

| ML Algorithms              | Evaluation Score (Accuracy)                   |
| --------------------- | ---------------------     |
| Logistic Regression     | 89.7 %     |
| Support Vector Machine   | 87.1 %          |
| Decision Tree     | 92.3 %       |
| Random Forest    | 94.8 %       |
| K Nearest Neighbour    | 94.8 %       |

## 📡 Key Observations

- Logistic Regression and Support Vector Machine (linear): Both models have high precision, recall, and F1-scores of around 0.88 to 0.94, and accuracy of 0.897. This suggests that they are performing well on this dataset, correctly identifying and predicting positive instances.
- Decision Tree: The decision tree model has slightly higher precision and recall than the linear models, with an F1-score of 0.953. This indicates that the decision tree is effectively capturing the relationships in the data and providing a good balance between precision and recall.
- Random Forest: The random forest model has high precision, recall, and F1-score of around 0.94 to 0.97, and accuracy of 0.949. It's performing well, similar to the decision tree, but with potentially better generalization due to the ensemble nature of the random forest.
- K-Nearest Neighbor: This model also has high precision, recall, and F1-score of around 0.94 to 0.97, and accuracy of 0.949. It's showing similar performance to the decision tree and random forest models.​

## 📡 How to Run the app
### 1. Start the Fast API server
`uvicorn main:app --reload`

### 2. For FastAPI-based prediction
`streamlit run streamlit_ui/streamlit_UI_API.py`

### 3. For direct model usage
`streamlit run streamlit_ui/streamlit_UI.py`

## 🖼️ Screenshot

### 🔹 Streamlit + FastAPI App Preview

![Streamlit + FastAPI](Streamlit%20+%20Fast%20API.png)

### 🧾 API Documentation Preview

![FastAPI Docs](Fast%20API%20docs.png)


