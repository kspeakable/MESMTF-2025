import sqlite3
DB = "mesmtf.db"

def get_all_users():
    with sqlite3.connect(DB) as c:
        return c.execute("SELECT id,username,role FROM users").fetchall()

def delete_user(uid):
    with sqlite3.connect(DB) as c:
        c.execute("DELETE FROM users WHERE id=?", (uid,))

def get_all_appointments():
    with sqlite3.connect(DB) as c:
        return c.execute("SELECT id,patient,doctor,date,status FROM appointments").fetchall()

def delete_appointment(aid):
    with sqlite3.connect(DB) as c:
        c.execute("DELETE FROM appointments WHERE id=?", (aid,))

def get_all_records_admin():
    with sqlite3.connect(DB) as c:
        return c.execute("SELECT * FROM medical_records").fetchall()

def delete_record(rid):
    with sqlite3.connect(DB) as c:
        c.execute("DELETE FROM medical_records WHERE id=?", (rid,))
