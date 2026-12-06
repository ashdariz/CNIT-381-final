
import requests
import urllib3
from requests.auth import HTTPBasicAuth

urllib3.disable_warnings(
    urllib3.exceptions.InsecureRequestWarning
)

SWITCH_IP = "10.10.10.11"
USERNAME = "cisco"
PASSWORD = "cisco"

url = (
    f"https://{SWITCH_IP}/restconf/data/"
    "ietf-interfaces:interfaces"
)

headers = {
    "Accept": "application/yang-data+json",
    "Content-Type": "application/yang-data+json"
}

response = requests.get(
    url,
    headers=headers,
    auth=HTTPBasicAuth(USERNAME, PASSWORD),
    verify=False,
    timeout=15
)

print(response)
print(response.text)

response.raise_for_status()
