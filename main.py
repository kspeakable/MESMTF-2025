import streamlit as st
from datetime import date
from database import init_db
from auth import login_user, register_user, reset_password
from diagnosis import diagnose
from appointments import get_all_doctors, book_appointment, get_appointments_for, get_appointments_for_doctor
from records import add_record, get_records_for, get_all_records
from admin import get_all_users, delete_user, get_all_appointments, delete_appointment, get_all_records_admin, delete_record
from export import export_appointments, export_medical_records
from prescription import build_prescription
from blog import add_post, get_posts, add_comment, get_comments

init_db()

st.title("MESMTF – Malaria & Typhoid Expert System")
st.markdown('<div style="background-color:#006b3c;color:white;padding:8px;border-radius:5px;text-align:center;">Ministry of Health & Social Services - Namibia</div>', unsafe_allow_html=True)

# ---------- DYNAMIC MENU ----------
if 'role' not in st.session_state:          # not logged in
    menu = ["Login", "Register", "Diagnose", "Community"]
else:
    role = st.session_state['role']
    menu = (
        ["My Patients", "Add Record", "Community", "Logout"] if role == "doctor" else
        ["All Records", "Export Data", "Community", "Logout"] if role == "admin" else
        ["Diagnose", "Book Appointment", "My Appointments", "My Records", "Community", "Logout"]
    )

choice = st.sidebar.selectbox("Menu", menu)

# ---------- LOGOUT HANDLER ----------
if choice == "Logout":
    for k in list(st.session_state.keys()):
        del st.session_state[k]
    st.rerun()          # forces menu rebuild → back to public items

# ---------- LOGIN ----------
if choice == "Login":
    u, p = st.text_input("Username"), st.text_input("Password", type="password")
    if st.button("Login"):
        r = login_user(u, p)
        if r:
            st.session_state['user'], st.session_state['role'] = u, r
            st.rerun()          # menu rebuilds with new role
        else:
            st.error("Invalid credentials")
    with st.expander("Forgot password?"):
        ru, rp = st.text_input("Reset username"), st.text_input("New password", type="password")
        if st.button("Reset"): st.success("Password updated") if reset_password(ru, rp) else st.error("User not found")

# ---------- REGISTER ----------
elif choice == "Register":
    u = st.text_input("Username", key="reg_user")
    p = st.text_input("Password", type="password", key="reg_pass")
    r = st.selectbox("Role", ["patient", "doctor", "admin"])
    if st.button("Register"):
        if register_user(u, p, r):
            st.success("Registered – login now")
        else:
            st.error("Username exists")

# ---------- DIAGNOSE ----------
elif choice == "Diagnose":
    if 'user' not in st.session_state:
        st.warning("Login first")
    else:
        col1, col2 = st.columns([3, 1])
        sym = col1.text_area("Symptoms (comma-separated)")
        severity = col2.slider("Severity boost", 0.5, 2.0, 1.0, 0.1,
                               help="1.0 = normal, >1 stronger, <1 weaker")
        if st.button("Diagnose"):
            dx, tx, conf, action = diagnose(sym, severity)
            st.write(f"**Diagnosis:** {dx}  ({conf}% confidence)")
            st.write(f"**Treatment:** {tx}")
            st.write(f"**Next action:** {action}")
            
# ---------- BOOK ----------
elif choice == "Book Appointment":
    if 'user' not in st.session_state or st.session_state['role'] != 'patient': st.warning("Patients only")
    else:
        docs = get_all_doctors()
        if not docs: st.warning("No doctors")
        else:
            doc, d = st.selectbox("Doctor", docs), st.date_input("Date")
            if st.button("Book"): book_appointment(st.session_state['user'], doc, str(d)); st.success("Booked")

# ---------- MY APPOINTMENTS ----------
elif choice == "My Appointments":
    if 'user' not in st.session_state: st.warning("Login first")
    else:
        rows = get_appointments_for(st.session_state['user'])
        if not rows: st.info("None")
        for doc, d, s in rows: st.write(f"Doctor: {doc} | Date: {d} | Status: {s}")

# ---------- MY PATIENTS ----------
elif choice == "My Patients":
    if st.session_state.get('role') != 'doctor': st.warning("Doctors only")
    else:
        rows = get_appointments_for_doctor(st.session_state['user'])
        if not rows: st.info("None")
        for pat, d, s in rows: st.write(f"Patient: {pat} | Date: {d} | Status: {s}")

# ---------- ADD RECORD ----------
elif choice == "Add Record":
    if st.session_state.get('role') != 'doctor': st.warning("Doctors only")
    else:
        pat, sym, dx, tx = st.text_input("Patient"), st.text_area("Symptoms"), st.text_input("Diagnosis"), st.text_input("Treatment")
        if st.button("Save"):
            add_record(pat, st.session_state['user'], sym, dx, tx)
            st.success("Saved")
            st.download_button("Download Prescription", build_prescription(st.session_state['user'], pat, dx, tx), file_name=f"prescription_{pat}.txt")

# ---------- MY RECORDS ----------
elif choice == "My Records":
    if 'user' not in st.session_state: st.warning("Login first")
    else:
        rows = get_records_for(st.session_state['user'])
        if not rows: st.info("None")
        for doc, sym, dx, tx, d in rows:
            st.write(f"Doctor: {doc} | Date: {d}"); st.write(f"Symptoms: {sym}"); st.write(f"Diagnosis: {dx}"); st.write(f"Treatment: {tx}"); st.write("---")

# ---------- ALL RECORDS (ADMIN) ----------
elif choice == "All Records":
    if st.session_state.get('role') != 'admin': st.warning("Admins only")
    else:
        st.header("Admin Panel")
        for uid, uname, role in get_all_users():
            c1, c2 = st.columns([4, 1])
            c1.write(f"{uname} ({role})")
            if c2.button("Del", key=f"du{uid}"): delete_user(uid); st.rerun()
        st.subheader("Appointments")
        for aid, pat, doc, d, s in get_all_appointments():
            c1, c2 = st.columns([4, 1])
            c1.write(f"{pat} → {doc} | {d} ({s})")
            if c2.button("Del", key=f"da{aid}"): delete_appointment(aid); st.rerun()
        st.subheader("Medical Records")
        for rid, pat, doc, sym, dx, tx, d in get_all_records_admin():
            c1, c2 = st.columns([4, 1])
            c1.write(f"{pat} ← {doc} | {dx} ({d})")
            if c2.button("Del", key=f"dr{rid}"): delete_record(rid); st.rerun()

# ---------- EXPORT ----------
elif choice == "Export Data":
    if st.session_state.get('role') != 'admin': st.warning("Admins only")
    else:
        c1, c2 = st.columns(2)
        with c1:
            if st.button("Export Appointments"):
                with open(export_appointments(), "rb") as f: st.download_button("Download appointments.csv", f, file_name="appointments.csv")
        with c2:
            if st.button("Export Medical Records"):
                with open(export_medical_records(), "rb") as f: st.download_button("Download medical_records.csv", f, file_name="medical_records.csv")

# ---------- COMMUNITY ----------
elif choice == "Community":
    st.header("💬 Health Tips Blog")
    if 'user' not in st.session_state: st.warning("Login to post / comment")
    else:
        with st.form("new_post"):
            title, body = st.text_input("Title"), st.text_area("Body")
            if st.form_submit_button("Post"): add_post(st.session_state['user'], title, body); st.rerun()
    for pid, author, title, body, ts in get_posts():
        st.write(f"**{title}** — by {author} on {ts}"); st.write(body)
        with st.form(f"c{pid}"):
            if st.form_submit_button("Comment"): add_comment(pid, st.session_state['user'], st.text_area("Comment",key=f"tx{pid}")); st.rerun()
        for c_author, c_body, c_ts in get_comments(pid): st.write(f"→ {c_author}: {c_body}")
        st.write("---")
