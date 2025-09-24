import sqlite3, os
DB = "mesmtf.db"   # same folder as main.py
def init_db():
    with sqlite3.connect(DB) as c:
        c.executescript("""
CREATE TABLE IF NOT EXISTS users(id INTEGER PRIMARY KEY,username TEXT UNIQUE,password TEXT,role TEXT);
CREATE TABLE IF NOT EXISTS appointments(id INTEGER PRIMARY KEY,patient TEXT,doctor TEXT,date TEXT,status TEXT DEFAULT 'Pending');
CREATE TABLE IF NOT EXISTS medical_records(id INTEGER PRIMARY KEY,patient TEXT,doctor TEXT,symptoms TEXT,diagnosis TEXT,treatment TEXT,date TEXT DEFAULT CURRENT_DATE);
CREATE TABLE IF NOT EXISTS posts(id INTEGER PRIMARY KEY,author TEXT,title TEXT,body TEXT,timestamp TEXT DEFAULT CURRENT_DATE);
CREATE TABLE IF NOT EXISTS comments(id INTEGER PRIMARY KEY,post_id INTEGER,author TEXT,body TEXT,timestamp TEXT DEFAULT CURRENT_DATE);
        """)
