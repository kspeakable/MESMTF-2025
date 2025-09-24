import sqlite3
DB = "mesmtf.db"

def get_all_doctors():
    with sqlite3.connect(DB) as c:
        return [r[0] for r in c.execute("SELECT username FROM users WHERE role='doctor'").fetchall()]

def book_appointment(patient, doctor, date_str):
    with sqlite3.connect(DB) as c:
        c.execute("INSERT INTO appointments(patient,doctor,date) VALUES (?,?,?)", (patient, doctor, date_str))

def get_appointments_for(patient):
    with sqlite3.connect(DB) as c:
        return c.execute("SELECT doctor,date,status FROM appointments WHERE patient=?", (patient,)).fetchall()

def get_appointments_for_doctor(doctor):
    with sqlite3.connect(DB) as c:
        return c.execute("SELECT patient,date,status FROM appointments WHERE doctor=?", (doctor,)).fetchall()
