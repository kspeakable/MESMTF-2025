import sqlite3
DB = "mesmtf.db"

def add_record(patient, doctor, symptoms, diagnosis, treatment):
    with sqlite3.connect(DB) as c:
        c.execute("INSERT INTO medical_records(patient,doctor,symptoms,diagnosis,treatment) VALUES (?,?,?,?,?)",
                  (patient, doctor, symptoms, diagnosis, treatment))

def get_records_for(patient):
    with sqlite3.connect(DB) as c:
        return c.execute("SELECT doctor,symptoms,diagnosis,treatment,date FROM medical_records WHERE patient=?", (patient,)).fetchall()

def get_all_records():
    with sqlite3.connect(DB) as c:
        return c.execute("SELECT * FROM medical_records").fetchall()
