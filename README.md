# IT Training Demo (Version 2)

A lightweight support ticket prototype deployed on Nginx inside a VMware Ubuntu lab environment, accompanied by an automated Python health-check script (`check.py`) and layered fault diagnostics documentation.

## Project Overview (v2)
- Displays 10 realistic IT support requests (`ID`, `Title`, `Category`, `Priority`, `Status`) tailored to IT infrastructure operations (`Network`, `Printers`, `OS / System`, `Servers & Virtualization`, `Software & Inventory`, `IP Phones`, `Access`, `Email`).
- Supports adding new requests with empty-title validation, live status summary counters (`Total`, `New`, `In Progress`, `Completed`), real-time title search, and status filtering.
- Includes a **Reset Demo Data** button to restore the default 10 items.
- Note: Data is stored locally in the browser (`localStorage`) and is not shared between users.

## Lab Setup & Access
- **Server VM (`ubuntu-server`):** `192.168.74.128` (Running Nginx serving `/var/www/html/index.html`)
- **Client VM (`ubuntu-client`):** `192.168.74.129`
- **Access URL from Client:** `http://192.168.74.128` (or `http://lab-server.local` after local `/etc/hosts` mapping)

## Health Check Script (`check.py`)
An automated monitoring script located on the server that verifies both the `nginx` systemd service status and the HTTP `200 OK` response from `http://127.0.0.1` (5-second timeout):
```bash
python3 check.py
echo "Exit Code: $?"
