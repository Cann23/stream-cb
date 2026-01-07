import os
import random
import sys
import string
from db import *

# generate random data
def generate_random_data(count):

    # Initialize the database if not os.path.exists('config.db'):
    if not os.path.exists('config.db'):
        init_db()

    applications = ['app1', 'app2']
    regions = ['region1', 'region2', 'region3']

    # possible configuration values
    values_pool = {
        'bandwidth': ['50 GB/s', '104857600 KB/s', '204800 MB/s', '250 GB/s'],
        'FP_rate': ['20 GF/s', '50000 MF/s', '100000000 KF/s', '150 GF/s'],
        'latency': ['10 ms', '0.005 s', '20000 us', '40 ms'],
        'runtime': ['10.0 s', '20000.0 ms', '0.5 min', '45.0 s']
    }

    values_names = list(values_pool.keys())
    
    for _ in range(count):
        app = random.choice(applications)
        region = random.choice(regions)

        # choose at least 2 random values
        num_values = random.randint(2, len(values_names))
        selected_values = random.sample(values_names, num_values)

        config = {
            "application": app,
            "region": region,
            "commit_hash": ''.join(random.choices('abcdef0123456789', k=7)),
            "value": {}
        }

        for selected_value in selected_values:
            config["value"][selected_value] = random.choice(values_pool[selected_value])

        store_config(config)

    print(f"{count} Random data successfully generated.")

if __name__ == "__main__":
    count = int(sys.argv[1]) if len(sys.argv) > 1 else 10
    generate_random_data(count)