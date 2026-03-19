import sqlite3

DB_NAME = "swipes.db"

def criar_tabela():
    conn = sqlite3.connect(DB_NAME)
    c = conn.cursor()

    c.execute("""
        CREATE TABLE IF NOT EXISTS swipes (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            timestamp TEXT,
            touch TEXT,
            accel TEXT,
            resultado TEXT
        );
    """)

    conn.commit()
    conn.close()

def salvar_swipe(timestamp, touch, accel, resultado):
    conn = sqlite3.connect(DB_NAME)
    c = conn.cursor()

    c.execute("""
        INSERT INTO swipes (timestamp, touch, accel, resultado)
        VALUES (?, ?, ?, ?);
    """, (timestamp, touch, accel, resultado))

    conn.commit()
    conn.close()
