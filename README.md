# STREAM Benchmark Dashboard

This tool collects benchmark results, stores them in SQLite, and visualizes them in an interactive Plotly dashboard.

It supports:

* live dashboard (via local web server)
* single-file offline dashboard (shareable HTML)

---

# 1. Add benchmark results

Example:

```bash
./src/add_cb.py -application "STREAM" -region "TestCluster" \
  -value "Copy=23526.3MB/s" \
         "Scale=17374.0MB/s" \
         "Add=19743.3MB/s" \
         "Triad=19625.5MB/s"
```

This stores results in `data/config.db`.

---

# 2. Inspect DB

```bash
python src/read_data.py
```

---

# 3. Visualization (interactive development mode)

Export JSON (optional legacy mode):

```bash
python src/export_data.py
```

Start local server:

```bash
python3 -m http.server 8000 --directory dashboard
```

Open in browser:

```
http://localhost:8000/dashboard.html
```

---

# 4. Generate single-file offline dashboard

Create a self-contained HTML file:

```bash
python src/export_html.py
```

This produces:

```
dashboard/dashboard_offline.html
```


---

# 5. Typical workflow

```bash
# add new benchmark
python src/add_cb.py ...

# regenerate offline report
python src/export_html.py

# open or share
dashboard/dashboard_offline.html
```

---

# 6. Run Options

### 1 — run with random values

```bash
python3 src/add_cb.py -application "STREAM" -region "TestCluster" -value $METRIC_ARGS
```

### 2 — run with generated arguments

```bash
python3 src/add_cb.py $CONTEXT_ARGS -value $METRIC_ARGS
```

### 3 — fixed test values

```bash
python3 src/add_cb.py -application "STREAM" -host "TestMachine" \
  -region "copy" -max_entries=3 \
  -value "bandwidth=10.0MB/s" "flops=1.2GF/s" "iterations=100"
```

```bash
python3 src/add_cb.py -application "STREAM" -host "TestMachine" \
  -region "scale" -max_entries=3 \
  -value "bandwidth=10.0MB/s" "flops=1.1GF/s" "iterations=100"
```

```bash
python3 src/add_cb.py -application "STREAM" -host "TestMachine" \
  -region "add" -max_entries=3 \
  -value "bandwidth=10.0MB/s" "flops=1.3GF/s" "iterations=100"
```

```bash
python3 src/add_cb.py -application "STREAM" -host "TestMachine" \
  -region "triad" -max_entries=3 \
  -value "bandwidth=10.0MB/s" "flops=1.4GF/s" "iterations=100"
```

---

# 7. Files overview

```
stream-cb/
├── src/
│   ├── add_cb.py          # add benchmark entries
│   ├── db.py              # database layer
│   ├── export_data.py     # export DB to JSON (legacy)
│   ├── export_html.py     # offline dashboard exporter
│   ├── generate_data.py   # data generation helper
│   ├── parse_stream.py    # parse STREAM benchmark output
│   └── read_data.py       # inspect DB in console
├── dashboard/
│   ├── dashboard.html          # dashboard template (dev mode)
│   ├── dashboard_offline.html  # generated standalone dashboard
│   └── unit.js                 # unit conversion logic
├── data/                  # runtime data (gitignored)
│   ├── config.db          # SQLite database
│   └── data.json          # exported JSON (optional)
├── stream/
│   └── stream.c           # STREAM benchmark source
├── .gitignore
├── .gitlab-ci.yml
└── README.md
```

---

