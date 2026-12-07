# CNIT-381-final

Sebastian Armendariz, Jonah Kilker

Final project for CNIT 381 Network Automation. This project consists of Ansible automation, RESTCONF automation, and CI/CD. It is designed to be run on an end user terminal.

To run playbooks: Set initial configs, then run `ansible-playbook playbooks/*.yaml` to run on all devices.

Playbook 1: Verify connectivity by reading simple data.

Playbook 2: Basic configuration (hostnames, IPs)

Playbook 3: EIGRP config.

Playbook 4: VLANS.

Playbook 5: Basic network services (NTP, logging)

Playbook 6: Automated backup.

RESTCONF simply reads some data and makes a small change to a loopback on Switch1. CI/CD pipeline is basic validation and linting to make sure our files aren't insane.
