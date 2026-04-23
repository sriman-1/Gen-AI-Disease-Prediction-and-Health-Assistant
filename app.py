import sys
import os

sys.path.append(os.path.dirname(os.path.dirname(__file__)))

import streamlit as st
import pickle
import numpy as np
from explanation import explain_prediction
from chatbot.chat_engine import chat_with_ai


model = pickle.load(open('models/disease_model.pkl', "rb"))

st.title('AI Disease Prediction System')

age = st.number_input("Age")
sex = st.selectbox("Sex (1 = male, 0 = female)", [0, 1])
cp = st.number_input("Chest Pain Type")
trestbps = st.number_input("Resting BP")
chol = st.number_input("Cholesterol")
fbs = st.selectbox("Fasting Blood Sugar", [0, 1])
restecg = st.number_input("Rest ECG")
thalach = st.number_input("Max Heart Rate")
exang = st.selectbox("Exercise Angina", [0, 1])
oldpeak = st.number_input("Oldpeak")
slope = st.number_input("Slope")
ca = st.number_input("CA")
thal = st.number_input("Thal")




if st.button('predict Disease'):
    
    data = np.array([[
    age, sex, cp, trestbps, chol, fbs,
    restecg, thalach, exang, oldpeak,
    slope, ca, thal
]])

    prediction = model.predict(data)[0]

    st.session_state["prediction"] = prediction

    st.subheader('Prediction Disease')
    st.write(prediction)

    explanation = explain_prediction(prediction)

    st.subheader("AI Explanation")
    st.write(explanation)




st.title("AI Diease chat Assistant")

user_question = st.text_input('Ask Health-related questions')

if st.button('Ask AI'):
    health_data = {
        "age": age,
        "sex": sex,
        "chest_pain_type": cp,
        "resting_bp": trestbps,
        "cholesterol": chol,
        "fasting_blood_sugar": fbs,
        "rest_ecg": restecg,
        "max_heart_rate": thalach,
        "exercise_angina": exang,
        "oldpeak": oldpeak,
        "slope": slope,
        "ca": ca,
        "thal": thal
    }
    
    Answer = chat_with_ai(user_question,st.session_state['prediction'],health_data)

    st.write('AI response : ')
    st.write(Answer)