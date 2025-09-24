import csv, sqlite3
DB = "mesmtf.db"

def _table_to_csv(query, filename, header):
    with sqlite3.connect(DB) as c:
        rows = c.execute(query).fetchall()
    with open(filename, "w", newline='', encoding='utf-8') as f:
        cw = csv.writer(f); cw.writerow(header); cw.writerows(rows)
    return filename

def export_appointments():
    return _table_to_csv("SELECT patient,doctor,date,status FROM appointments",
                         "appointments.csv", ["Patient","Doctor","Date","Status"])

def export_medical_records():
    return _table_to_csv("SELECT patient,doctor,symptoms,diagnosis,treatment,date FROM medical_records",
                         "medical_records.csv", ["Patient","Doctor","Symptoms","Diagnosis","Treatment","Date"])
