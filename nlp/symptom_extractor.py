SYMPTOMS = [
    "fever",
    "cough",
    "headache",
    "dizziness",
    "chest pain",
    "fatigue",
    "nausea",
    "vomiting",
    "shortness of breath"
]

def extract_symptoms(text):
    text = text.lower()
    found = []

    for symptom in SYMPTOMS:
        if symptom in text:
            found.append(symptom)

    return found