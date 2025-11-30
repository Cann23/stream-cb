import sqlite3
from datetime import datetime

# initialize the database
def init_db():
    conn = sqlite3.connect('config.db')
    cursor = conn.cursor()

    cursor.execute('''
        CREATE TABLE IF NOT EXISTS Config (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            application TEXT NOT NULL,
            region TEXT NOT NULL,
            created_at TEXT NOT NULL
        )
    ''')

    cursor.execute('''
    CREATE TABLE IF NOT EXISTS ConfigValues (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        config_id INTEGER,
        key TEXT,
        value TEXT,
        FOREIGN KEY(config_id) REFERENCES Config(id)
    )''')


    conn.commit()
    conn.close()

# store the configuration in the database
def store_config(config):
    conn = sqlite3.connect('config.db')
    cursor = conn.cursor()  

    cursor.execute(
        "INSERT INTO Config (application, region, created_at) VALUES (?, ?, ?)",
        (config["application"], config["region"], datetime.now().isoformat())
    )

    config_id = cursor.lastrowid

    for key, value in config["value"].items():
        cursor.execute(
            "INSERT INTO ConfigValues (config_id, key, value) VALUES (?, ?, ?)",
            (config_id, key, value)
        )

    conn.commit()
    conn.close()

    return config_id