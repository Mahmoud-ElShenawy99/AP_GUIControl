import yaml


def configurations_loader() -> dict:
    filename = "Resources/Files/cfg.yml"
    with open(filename, 'r') as yaml_file:
        data = yaml.safe_load(yaml_file)
    return data


def configurations_dumper(data, filename):
    with open(filename, 'w') as yaml_file:
        yaml.dump(data, yaml_file, default_flow_style=False)


if __name__ == '__main__':
    print(configurations_loader().get("Cameras"))
