import os
import random
from db import *

# generate random data
def generate_random_data():

    # Initialize the database if not os.path.exists('config.db'):
    if not os.path.exists('config.db'):
        init_db()

    applications = ['app1', 'app2']
    regions = ['region1', 'region2', 'region3']
    values = ['bandwidth=100 GB/s', 'bandwidth=200 GB/s', 
              'FP_rate=50 GF/s', 'FP_rate=150 GF/s', 
              'latency=10 ms', 'latency=20 ms']
    
    for app in applications:
        for region in regions:
            
            # choose at least 2 random values
            num_values = random.randint(2, len(values))
            selected_values = random.sample(values, num_values)

            config = {
                "application": app,
                "region": region,
                "value": {}
            }

            for pair in selected_values:
                key, value = pair.split('=')
                config["value"][key] = value

            # print("Storing config for Application:", app, "Region:", region, "Values:", config["value"])
            store_config(config)

    print("Random data successfully generated.")

if __name__ == "__main__":
    generate_random_data()