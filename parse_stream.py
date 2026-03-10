import re
import sys

logfile = "stream/stream.log"

# Allow optional argument
if len(sys.argv) > 1:
    logfile = sys.argv[1]

with open(logfile, "r") as f:
    output = f.read()

# Patterns to extract bandwidth numbers
patterns = {
    "Copy": r"Copy:\s+([0-9.]+)",
    "Scale": r"Scale:\s+([0-9.]+)",
    "Add": r"Add:\s+([0-9.]+)",
    "Triad": r"Triad:\s+([0-9.]+)"
}

metrics = {}

for key, pattern in patterns.items():
    match = re.search(pattern, output)
    if match:
        metrics[key] = float(match.group(1))

# Convert to CB metric format
metric_args = []
for k, v in metrics.items():
    metric_args.append(f"{k}={v}MB/s")

# Print for CI usage
print(" ".join(metric_args))