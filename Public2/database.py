import sqlite3

def init_db():
    conn = sqlite3.connect("transport.db")
    c = conn.cursor()
    c.execute("CREATE TABLE IF NOT EXISTS tracking (id TEXT, driver TEXT, phone TEXT, vehicle TEXT)")
    conn.commit()
    conn.close()

def save_tracking(track_id, data):
    conn = sqlite3.connect("transport.db")
    c = conn.cursor()
    c.execute("INSERT INTO tracking VALUES (?, ?, ?, ?)", (track_id, data["driver"], data["phone"], data["vehicle"]))
    conn.commit()
    conn.close()

def get_tracking(track_id):
    conn = sqlite3.connect("transport.db")
    c = conn.cursor()
    c.execute("SELECT * FROM tracking WHERE id=?", (track_id,))
    result = c.fetchone()
    conn.close()
    return result
