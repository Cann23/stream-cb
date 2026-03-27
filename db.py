import sqlite3
from datetime import datetime

# Database file: config.db
DB_FILE = 'config.db'

# initialize the database
def init_db():
    conn = sqlite3.connect(DB_FILE)
    cursor = conn.cursor()

    cursor.execute('''
        CREATE TABLE IF NOT EXISTS Config (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            application TEXT NOT NULL,
            host TEXT NOT NULL,
            region TEXT NOT NULL,
            commit_hash TEXT,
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
    conn = sqlite3.connect(DB_FILE)
    cursor = conn.cursor()  

    cursor.execute(
        "INSERT INTO Config (application, host, region, commit_hash, created_at) VALUES (?, ?, ?, ?, ?)",
        (
            config["application"],
            config["host"],
            config["region"],
            config["commit_hash"],
            datetime.now().isoformat()
        )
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

def get_all_configs():
    conn = sqlite3.connect(DB_FILE)
    cursor = conn.cursor()

    cursor.execute("SELECT id, application, host, region FROM Config")
    configs = cursor.fetchall()

    conn.close()
    return configs

def get_config_values(config_id):
    conn = sqlite3.connect(DB_FILE)
    cursor = conn.cursor()

    cursor.execute("SELECT key, value FROM ConfigValues WHERE config_id = ?",
                    (config_id,))
    values = cursor.fetchall()

    conn.close()
    return values