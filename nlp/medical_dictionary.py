MEDICAL_SYNONYMS = {
    "dyspnea": "shortness of breath",
    "pyrexia": "fever",
    "cephalalgia": "headache"
}

def normalize_medical_terms(text):
    text = text.lower()

    for term, replacement in MEDICAL_SYNONYMS.items():
        text = text.replace(term, replacement)

    return text