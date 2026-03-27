#!/usr/bin/env python3
import json
from db import get_all_data

def export_single_html():
    data = get_all_data()

    with open("dashboard.html") as f:
        html = f.read()

    with open("unit.js") as f:
        unit_js = f.read()

    # embed unit.js
    html = html.replace(
        '<script src="unit.js"></script>',
        f'<script>\n{unit_js}\n</script>'
    )

    # embed data
    data_script = f"<script>\nconst EMBEDDED_DATA = {json.dumps(data)};\n</script>"

    html = html.replace(
        "<script>\nlet rawData = [];",
        data_script + "\n<script>\nlet rawData = [];"
    )

    with open("dashboard_offline.html", "w") as f:
        f.write(html)

    print("Created dashboard_offline.html")


if __name__ == "__main__":
    export_single_html()