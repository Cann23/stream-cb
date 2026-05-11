from db import get_all_configs, get_config_values

# print database in console
def print_data():
    configs = get_all_configs()

    for config in configs:
        config_id, application, host, region = config
        values = get_config_values(config_id)

        # sort the values by key for consistent output
        values.sort()

        value_dict = {key: value for key, value in values}
        print(f"Application: {application}, Host: {host}, Region: {region}, Values: {value_dict}")

if __name__ == "__main__":
    print_data()