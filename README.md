# STREAM Benchmark Dashboard

This tool collects benchmark results, stores them in SQLite, and visualizes them in an interactive Plotly dashboard.

It supports:

* live dashboard (via local web server)
* single-file offline dashboard (shareable HTML)

---

# 1. Add benchmark results

Example:

```
./add_cb.py -application "STREAM" -region "TestCluster" \
  -value "Copy=23526.3MB/s" \
         "Scale=17374.0MB/s" \
         "Add=19743.3MB/s" \
         "Triad=19625.5MB/s"
```

This stores results in `config.db`.

---

# 2. Inspect DB

```
python read_data.py
```

---

# 3. Visualization (interactive development mode)

Export JSON (optional legacy mode):

```
python export_data.py
```

Start local server:

```
python3 -m http.server 8000
```

Open in browser:

```
http://localhost:8000/dashboard.html
```

---

# 4. Generate single-file offline dashboard

Create a self-contained HTML file:

```
python export_html.py
```

This produces:

```
dashboard_offline.html
```


---

# 5. Typical workflow

```
# add new benchmark
python add_cb.py ...

# regenerate offline report
python export_html.py

# open or share
dashboard_offline.html
```

---

# 6. Run Options

### 1 — run with random values

```
python3 add_cb.py -application "STREAM" -region "TestCluster" -value $METRIC_ARGS
```

### 2 — run with generated arguments

```
python3 add_cb.py $CONTEXT_ARGS -value $METRIC_ARGS
```

### 3 — fixed test values

```
python3 add_cb.py -application "STREAM" -host "TestMachine" \
  -region "copy" -max_entries=3 \
  -value "bandwidth=10.0MB/s" "flops=1.2GF/s" "iterations=100"
```

```
python3 add_cb.py -application "STREAM" -host "TestMachine" \
  -region "scale" -max_entries=3 \
  -value "bandwidth=10.0MB/s" "flops=1.1GF/s" "iterations=100"
```

```
python3 add_cb.py -application "STREAM" -host "TestMachine" \
  -region "add" -max_entries=3 \
  -value "bandwidth=10.0MB/s" "flops=1.3GF/s" "iterations=100"
```

```
python3 add_cb.py -application "STREAM" -host "TestMachine" \
  -region "triad" -max_entries=3 \
  -value "bandwidth=10.0MB/s" "flops=1.4GF/s" "iterations=100"
```

---

# 7. Files overview

```
config.db                # SQLite database
dashboard.html           # dashboard template (dev mode)
dashboard_offline.html   # generated standalone dashboard
unit.js                  # unit conversion logic
export_html.py           # offline exporter
add_cb.py                # add benchmark entries
db.py                    # database layer
```

---

