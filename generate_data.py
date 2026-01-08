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
        'runtime': ['10.0 s', '20000.0 ms', '0.5 min', '45.0 s'],

        # --- NEW METRICS ---
        
        # Storage
        'Bytes':        ['1024 MB', '4 GB', '512 MiB', '1.5 TB'],
        
        # Operations
        'Flops':        ['500 GF', '2.5 TF', '100 MF'],
        'Cycles':       ['3 Gcyc', '500 Mcyc', '1.2 Tcyc'],
        'Requests':     ['5000 req', '2 kreq', '1 Mreq'],
        'Packets':      ['1000 packets', '50 kpackets', '2 Mpackets'],
        'Events':       ['500 events', '10 kevents', '1.5 Mevents'],

        # Physics
        'Watt':         ['250 W', '50 mW', '1.2 kW'],
        'Joule':        ['500 J', '2 kJ', '500 mJ'],
        'Frequency':    ['3.5 GHz', '2400 MHz', '800 MHz'],
        'Rotation':     ['1500 RPM', '2500 RPM', '0 RPM'],
        'TemperatureC': ['45 degC', '65 degC', '80.5 degC'],
        'TemperatureF': ['110 degF', '150 degF', '90 degF'],

        # General
        'Time':         ['3600 s', '2 h', '1.5 d', '45 min'],
        'Percentage':   ['50 %', '99.9 %', '12.5 %']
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