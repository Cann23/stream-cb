#!/usr/bin/env python

import argparse
import os
import re
import socket
from db import init_db, store_config

# parse the value argument
def parse_value(pair):
    if "=" not in pair:
        raise argparse.ArgumentTypeError(f"Invalid value: {pair}")
    
    key, value = pair.split("=", 1)
    return key.strip(), value.strip()

def main():

    # initialize the database
    init_db()

    default_host = socket.gethostname().split(".")[0]

    # initialize the configuration from the environment variables
    commit_hash = os.getenv("COMMIT_HASH", "unknown")
    
    config = {
        "application": os.getenv("APPLICATION", "myapp"),
        "host": os.getenv("HOST", default_host),
        "region": os.getenv("REGION", "main"),
        "commit_hash": commit_hash,
        "value": {}
    }

    # parse the CLI arguments
    parser = argparse.ArgumentParser(description="CLI parser")

    parser.add_argument('-application', help='Application name')
    parser.add_argument('-region', help='Region name')
    parser.add_argument('-host', help='Host name')
    parser.add_argument(
        '-value',
        nargs='+',
        type=parse_value,
        help='key=value pairs')
    
    args = parser.parse_args()

    # overwrite the configuration with the CLI arguments if they are provided
    if args.application:
        config["application"] = args.application
    if args.region:
        config["region"] = args.region
    if args.host:
        config["host"] = args.host
    if args.value:
        for key, value in args.value:
            # Example: "165GB/s" -> "165 GB/s"
            if re.search(r'\d[a-zA-Z]', value):
                value = re.sub(r'(\d)([a-zA-Z])', r'\1 \2', value)
            config["value"][key] = value

    # print the configuration
    print("Application: ", config["application"])
    print("Host: ", config["host"])
    print("Region: ", config["region"])
    print("Commit Hash: ", config["commit_hash"])
    print("Values: ")
    if config["value"]:
        for key, value in config["value"].items():
            print(f"  {key}: {value}")

    # store the configuration in the database
    config_id = store_config(config)
    print("Config ID: ", config_id)
    
    
if __name__ == '__main__':
    main()