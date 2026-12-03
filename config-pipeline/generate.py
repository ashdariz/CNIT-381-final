
import os
import yaml
import ipaddress
from jinja2 import Environment, FileSystemLoader


def validate_devices(devices):
    seen_ips = set()

    for device in devices:
        for interface in device.get("interfaces", []):
            ip = interface["ip"]

            try:
                address = ipaddress.ip_interface(ip)
            except ValueError:
                raise ValueError(
                    f"Invalid IP address: {ip} on {device['hostname']}"
                )

            if address.ip in seen_ips:
                raise ValueError(f"Duplicate IP address: {address.ip}")

            seen_ips.add(address.ip)


def main():
    with open("devices.yml", "r") as file:
        data = yaml.safe_load(file)

    devices = data["devices"]

    validate_devices(devices)

    env = Environment(
        loader=FileSystemLoader("."),
        trim_blocks=True,
        lstrip_blocks=True
    )

    template = env.get_template("template.j2")

    os.makedirs("configs", exist_ok=True)

    for device in devices:
        config = template.render(device=device)

        filename = f"configs/{device['hostname']}.cfg"

        with open(filename, "w") as file:
            file.write(config)

        print(f"Generated configuration: {filename}")

    print("All configurations generated successfully!")


if __name__ == "__main__":
    main()
