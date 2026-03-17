import sys
import os

sys.path.append(os.path.dirname(os.path.abspath(__file__)))

import pandas as pd
import pickle

from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression

from nlp.preprocess import preprocess_text
from nlp.medical_dictionary import normalize_medical_terms

df = pd.read_csv("medical_notes.csv")

# normalize medical terms
df["text"] = df["text"].apply(normalize_medical_terms)

# preprocess text
df["clean_text"] = df["text"].apply(preprocess_text)

X = df["clean_text"]
y = df["label"]

vectorizer = TfidfVectorizer()

X_vec = vectorizer.fit_transform(X)

model = LogisticRegression(max_iter=1000)
model.fit(X_vec, y)

# save model
with open("model.pkl", "wb") as f:
    pickle.dump(model, f)

# save vectorizer
with open("vectorizer.pkl", "wb") as f:
    pickle.dump(vectorizer, f)

print("Model trained and saved.")