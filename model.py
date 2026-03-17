import pickle

from nlp.preprocess import preprocess_text
from nlp.medical_dictionary import normalize_medical_terms

model = pickle.load(open("model.pkl", "rb"))
vectorizer = pickle.load(open("vectorizer.pkl", "rb"))

def predict_condition(text):

    text = normalize_medical_terms(text)
    text = preprocess_text(text)

    vect = vectorizer.transform([text])

    prediction = model.predict(vect)[0]
    probability = model.predict_proba(vect).max()

    return prediction, probability