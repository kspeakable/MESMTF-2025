from datetime import datetime

def build_prescription(doc, pat, dx, tx, _=None):
    now = datetime.now().strftime("%d-%b-%Y  %H:%M")
    return f"""
----------------------------------------
 MINISTRY OF HEALTH - PRESCRIPTION
----------------------------------------
Doctor : {doc}
Patient: {pat}
Date   : {now}

Diagnosis:
{dx}

Treatment:
{tx}
----------------------------------------
"""
