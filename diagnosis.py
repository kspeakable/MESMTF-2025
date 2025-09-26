import re, math

# ---------- EXPERT WEIGHTS ----------
RULES = {
    "malaria": {"abdominal pain":3, "vomiting":3, "sore throat":3, "headache":2, "fatigue":2, "cough":2},
    "typhoid": {"abdominal pain":3, "stomach issues":3, "constipation":2, "weakness":2},
}
ALL_SYMPTOMS = set(s for d in RULES.values() for s in d.keys())

def diagnose(symptoms: str, severity_boost: float = 1.0):
    tokens = re.findall(r"[a-z]+", symptoms.lower())
    scores = {"malaria": 0, "typhoid": 0}
    for tok in tokens:
        for disease, weights in RULES.items():
            scores[disease] += weights.get(tok, 0) * severity_boost   # <-- apply slider

    total = sum(scores.values())
    if total == 0:
        return "Unclear", "See a doctor", 0.0, "Ask for more symptoms"

    max_score = max(scores.values())
    confidence = round(max_score / total * 100, 1)
    disease = max(scores, key=scores.get)
    treatment = {"malaria": "Artemether-Lumefantrine", "typhoid": "Ciprofloxacin"}.get(disease, "See a doctor")
    next_action = "Chest X-ray + lab" if confidence < 80 else "Drug administration only"
    return disease, treatment, confidence, next_action
