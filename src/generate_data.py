import os
import random
import sys
from db import *

# generate random data
def generate_random_data(count):
    if not os.path.exists("config.db"):
        init_db()

    applications = ["app1", "app2", "stream", "hpcg"]
    hosts = ["node01", "node02"]
    regions = ["copy", "add", "triad", "scale"]

    values_pool = {
        # STREAM-like
        "bandwidth": ["120 GiB/s", "96 GiB/s", "80 GiB/s"],

        # Compute
        "flops": ["350 GFlops/s", "420 GFlops/s", "1.1 TFlops/s"],

        # Misc
        "iterations": ["10", "25", "50", "100"],
    }

    metric_names = list(values_pool.keys())

    for _ in range(count):
        app = random.choice(applications)
        host = random.choice(hosts)
        region = random.choice(regions)

        # choose some metrics
        selected = random.sample(
            metric_names,
            random.randint(3, min(7, len(metric_names)))
        )

        config = {
            "application": app,
            "host": host,
            "region": region,
            "commit_hash": "".join(random.choices("abcdef0123456789", k=7)),
            "max_entries": random.choice([10, 20, 50, 100]),
            "value": {}
        }

        for metric in selected:
            config["value"][metric] = random.choice(values_pool[metric])

        store_config(config)

    print(f"{count} random rows generated successfully.")


if __name__ == "__main__":
    count = int(sys.argv[1]) if len(sys.argv) > 1 else 10
    generate_random_data(count)