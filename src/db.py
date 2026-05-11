import sqlite3
import os
from datetime import datetime

# Database file: config.db
DB_FILE = os.path.join(os.path.dirname(__file__), '..', 'data', 'config.db')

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
            max_entries INTEGER DEFAULT 365,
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

    # performance index
    cursor.execute("""
    CREATE INDEX IF NOT EXISTS idx_config_group
    ON Config(application, host, region, created_at)
    """)

    conn.commit()
    conn.close()

# store the configuration in the database
def store_config(config):
    conn = sqlite3.connect(DB_FILE)
    cursor = conn.cursor()  

    cursor.execute(
        "INSERT INTO Config (application, host, region, commit_hash, max_entries, created_at) VALUES (?, ?, ?, ?, ?, ?)",
        (
            config["application"],
            config["host"],
            config["region"],
            config["commit_hash"],
            config["max_entries"],
            datetime.now().isoformat()
        )
    )

    config_id = cursor.lastrowid

    for key, value in config["value"].items():
        cursor.execute(
            "INSERT INTO ConfigValues (config_id, key, value) VALUES (?, ?, ?)",
            (config_id, key, value)
        )

        # LIMIT: keep only the newest N entries per (app, host, region),
    # where N is the max_entries value of the most recently inserted row in that group.
    cursor.execute("""
        DELETE FROM Config
        WHERE id IN (
            SELECT id FROM (
                SELECT id,
                       ROW_NUMBER() OVER (
                           PARTITION BY application, host, region
                           ORDER BY datetime(created_at) DESC
                       ) AS rn,
                       FIRST_VALUE(max_entries) OVER (
                           PARTITION BY application, host, region
                           ORDER BY datetime(created_at) DESC
                       ) AS latest_max_entries
                FROM Config
            )
            WHERE rn > latest_max_entries
        )
    """)

    # remove orphan values
    cursor.execute("""
        DELETE FROM ConfigValues
        WHERE config_id NOT IN (SELECT id FROM Config)
    """)
    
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

def get_all_data():
    conn = sqlite3.connect(DB_FILE)
    cursor = conn.cursor()

    cursor.execute("""
        SELECT id, application, host, region, commit_hash, max_entries, created_at
        FROM Config
        ORDER BY datetime(created_at)
    """)

    configs = cursor.fetchall()

    result = []

    for config_id, application, host, region, commit_hash, max_entries, created_at in configs:
        cursor.execute("""
            SELECT key, value
            FROM ConfigValues
            WHERE config_id = ?
        """, (config_id,))

        values = cursor.fetchall()

        result.append({
            "id": config_id,
            "application": application,
            "host": host,
            "region": region,
            "commit_hash": commit_hash,
            "max_entries": max_entries,
            "created_at": created_at,
            "values": {k: v for k, v in values}
        })

    conn.close()
    return result