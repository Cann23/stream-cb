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
        # --- 1. COMPLEX / SPECIFIC UNITS ---
        # Bandwidth (Base: B/s, Target: GB/s [IEC])
        # Testing: "GB/s", "MB/s", mixed case "bytes/s"
        'bandwidth': ['50 GB/s', '1024 MB/s', '500000 KB/s', '1.5 TB/s'],

        # FP Rate (Base: F/s, Target: GF/s [SI])
        # Testing: "GFlops/s", "TF/s", "Mflop/s"
        'FP_rate': ['200 GF/s', '1.2 TF/s', '500 MF/s', '0.5 TFlops/s'],


        # --- 2. STANDARD UNITS ---
        # Bytes (Base: B, Target: GB [IEC])
        # Testing: "MiB", "GB", "bytes"
        'Bytes': ['1024 MB', '4 GB', '512 MiB', '204800 KB'],

        # Packets (Base: packets, Target: M [SI])
        # Testing: "pkt" alias, "Packets" full name, "kpackets" prefix
        'Packets': ['1000 packets', '50 kpackets', '2 Mpackets', '50000 pkt'],

        # Flops (Base: FLOPS, Target: G [SI])
        # Testing: "GFLOPS", "TFlops"
        'Flops': ['500 GFLOPS', '2.5 TFlops', '100 MFLOPS'],

        # Cycles (Base: cycles, Target: G [SI])
        # Testing: "Gcycles", "Mcyc" abbreviation (if regex allows, otherwise full)
        'Cycles': ['3 Gcycles', '500 Mcycles', '1.2 Tcycles'],

        # Events (Base: events, Target: M [SI])
        # Testing: "events", "evt"
        'Events': ['500 events', '10 kevents', '1.5 Mevents', '5000 evt'],

        # Requests (Base: requests, Target: k [SI])
        # Testing: "req", "Requests"
        'Requests': ['5000 req', '2 krequests', '1 Mreq'],


        # --- 3. PHYSICS & ENERGY ---
        # Power (Base: W, Target: W [SI])
        # Testing: "mW", "kW", "W"
        'Watt': ['250 W', '5000 mW', '1.2 kW', '0.5 W'],

        # Energy (Base: J, Target: J [SI])
        # Testing: "J", "kJ"
        'Joule': ['500 J', '2 kJ', '500 mJ', '0.05 kJ'],

        # Frequency (Base: Hz, Target: GHz [SI])
        # Testing: "GHz", "MHz"
        'Frequency': ['3.5 GHz', '2400 MHz', '800 MHz', '4.2 GHz'],

        # Rotation (Base: RPM, Target: RPM [SI])
        'Rotation': ['1500 RPM', '2500 RPM', '0 RPM', '600 RPM'],

        # Temperature (No prefixes usually)
        'TemperatureC': ['45 degC', '65 degC', '80.5 degC', '30 C'],
        'TemperatureF': ['110 degF', '150 degF', '90 degF'],


        # --- 4. TIME & RATIOS ---
        # Latency (Base: s, Target: ms [SI])
        # Testing: "ms", "us" (micro), "s"
        'latency': ['15 ms', '200 us', '0.05 s', '10000 us'],

        # Runtime (Base: s, Target: s [SI])
        # Testing: "min", "h", "s" (Base Conversions!)
        'runtime': ['45 s', '1.5 min', '3000 ms', '0.01 h'],

        # Generic Time (Base: s, Target: s [SI])
        # Testing: "d" (days), "h", "s"
        'Time': ['3600 s', '2 h', '1.5 d', '45 min'],

        # Percentage (No prefixes)
        'Percentage': ['50 %', '99.9 %', '12.5 %', '100 %']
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