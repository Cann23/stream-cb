#!/usr/bin/env python3
import json
import os
import sys
sys.path.insert(0, os.path.dirname(__file__))
from db import get_all_data

_ROOT = os.path.dirname(os.path.dirname(__file__))  # repo root

def export_single_html():
    data = get_all_data()

    with open(os.path.join(_ROOT, 'dashboard', 'dashboard.html'), encoding="utf-8") as f:
        html = f.read()

    with open(os.path.join(_ROOT, 'dashboard', 'unit.js'), encoding="utf-8") as f:
        unit_js = f.read()

    # embed unit.js
    html = html.replace(
        '<script src="unit.js"></script>',
        f'<script>\n{unit_js}\n</script>'
    )

    # embed data
    embedded = f"const EMBEDDED_DATA = {json.dumps(data, ensure_ascii=False)};"
    html = html.replace(
        "/* __EMBEDDED_DATA_PLACEHOLDER__ */",
        embedded
    )

    if "EMBEDDED_DATA" not in html:
        raise RuntimeError("ERROR: EMBEDDED_DATA was not injected! Check placeholder in dashboard.html")
    if "unit.js" in html:
        raise RuntimeError("ERROR: unit.js was not inlined! Check src tag in dashboard.html")

    with open(os.path.join(_ROOT, 'dashboard', 'dashboard_offline.html'), "w", encoding="utf-8") as f:
        f.write(html)

    print("Created dashboard_offline.html")


if __name__ == "__main__":
    export_single_html()