def diagnose(symptoms):
    s = [x.strip().lower() for x in symptoms.split(",")]
    malaria_vs = {"abdominal pain","vomiting","sore throat"}
    typhoid_vs = {"abdominal pain","stomach issues"}
    m = sum(1 for x in s if x in malaria_vs)
    t = sum(1 for x in s if x in typhoid_vs)
    if m>t: return "Malaria","Artemether-Lumefantrine"
    if t>m: return "Typhoid Fever","Ciprofloxacin"
    return "Unclear","See a doctor"
