import sqlite3
import json
import os

_ROOT = os.path.dirname(os.path.dirname(__file__))  # repo root
DB_FILE = os.path.join(_ROOT, 'data', 'config.db')

def export_db_to_json(out_file=None):
    if out_file is None:
        out_file = os.path.join(_ROOT, 'data', 'data.json')
        
    conn = sqlite3.connect(DB_FILE)
    cursor = conn.cursor()

    cursor.execute("SELECT id, application, host, region, commit_hash, created_at FROM Config")
    configs = cursor.fetchall()

    result = []
    for config_id, application, host, region, commit_hash, created_at in configs:
        cursor.execute("""
            SELECT key, value FROM ConfigValues
            WHERE config_id = ?
        """, (config_id,))
        values = cursor.fetchall()

        result.append({
            "id": config_id,
            "application": application,
            "host": host,
            "region": region,
            "commit_hash": commit_hash,
            "created_at": created_at,
            "values": {k: v for k, v in values}
        })

    conn.close()

    with open(out_file, "w") as f:
        json.dump(result, f, indent=2)

    print(f"Exported to {out_file}")

if __name__ == "__main__":
    export_db_to_json()
