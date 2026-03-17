import streamlit as st

from model import predict_condition
from nlp.symptom_extractor import extract_symptoms

st.title("🩺 Medical Note Classifier")

st.write("Enter a clinical note and the model will predict the condition category.")

note = st.text_area("Clinical Note")

if st.button("Predict"):

    if len(note.strip()) < 5:
        st.warning("Please enter a valid clinical note.")

    else:
        symptoms = extract_symptoms(note)

        condition, confidence = predict_condition(note)

        st.subheader("Detected Symptoms")

        if symptoms:
            st.write(", ".join(symptoms))
        else:
            st.write("No known symptoms detected")

        st.subheader("Predicted Condition")
        st.write(condition)

        st.subheader("Confidence")
        st.write(round(confidence, 2))