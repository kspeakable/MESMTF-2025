import sqlite3
DB = "mesmtf.db"

def add_post(author, title, body):
    with sqlite3.connect(DB) as c:
        c.execute("INSERT INTO posts(author,title,body) VALUES (?,?,?)", (author, title, body))

def get_posts():
    with sqlite3.connect(DB) as c:
        return c.execute("SELECT id,author,title,body,timestamp FROM posts ORDER BY id DESC").fetchall()

def add_comment(post_id, author, body):
    with sqlite3.connect(DB) as c:
        c.execute("INSERT INTO comments(post_id,author,body) VALUES (?,?,?)", (post_id, author, body))

def get_comments(post_id):
    with sqlite3.connect(DB) as c:
        return c.execute("SELECT author,body,timestamp FROM comments WHERE post_id=?", (post_id,)).fetchall()
