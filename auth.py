import sqlite3, hashlib
DB = "mesmtf.db"
_hash = lambda p: hashlib.sha256(p.encode()).hexdigest()

def register_user(u, p, r):
    with sqlite3.connect(DB) as c:
        try:
            c.execute("INSERT INTO users(username,password,role) VALUES (?,?,?)", (u, _hash(p), r))
            return True
        except sqlite3.IntegrityError:
            return False

def login_user(u, p):
    with sqlite3.connect(DB) as c:
        row = c.execute("SELECT role FROM users WHERE username=? AND password=?", (u, _hash(p))).fetchone()
        return row[0] if row else None

def reset_password(u, p):
    with sqlite3.connect(DB) as c:
        c.execute("UPDATE users SET password=? WHERE username=?", (_hash(p), u))
        return c.rowcount > 0
