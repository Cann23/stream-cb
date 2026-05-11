import re
import sys

logfile = "stream/stream.log"

# Allow optional argument
if len(sys.argv) > 1:
    logfile = sys.argv[1]

with open(logfile, "r") as f:
    output = f.read()

# STREAM table: bytes/iter and flops/iter per kernel
KERNEL_TABLE = {
    "Copy":  {"bytes": 16, "flops": 0},
    "Scale": {"bytes": 16, "flops": 1},
    "Add":   {"bytes": 24, "flops": 1},
    "Triad": {"bytes": 24, "flops": 2},
}

# Extract number of iterations
iter_match = re.search(
    r"(?:executed\s+(\d+)\s+times|iterations[^\d]*(\d+))",
    output,
    re.IGNORECASE
)

iterations = int(next(g for g in iter_match.groups() if g)) if iter_match else 0

# Extract bandwidth (MB/s) per kernel
bw_patterns = {
    "Copy":  r"Copy:\s+([0-9.]+)",
    "Scale": r"Scale:\s+([0-9.]+)",
    "Add":   r"Add:\s+([0-9.]+)",
    "Triad": r"Triad:\s+([0-9.]+)",
}

metrics = {}

for key, pattern in bw_patterns.items():
    match = re.search(pattern, output)
    if match:
        metrics[key] = float(match.group(1))

for kernel, bw_mbs in metrics.items():
    bw_bytes_s = bw_mbs * 1e6
    bytes_per_iter = KERNEL_TABLE[kernel]["bytes"]
    flops_per_iter = KERNEL_TABLE[kernel]["flops"]

    if flops_per_iter > 0:
        flops_val = (bw_bytes_s / bytes_per_iter) * flops_per_iter / 1e6
        flops_str = f"{flops_val:.4f}MFlops/s"
    else:
        flops_str = "0.0MFlops/s"

    print(f"{kernel}|{bw_mbs}MB/s|{flops_str}|{iterations}")