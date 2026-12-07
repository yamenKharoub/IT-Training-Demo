# IT Training Demo (Version 2)

A lightweight support ticket prototype deployed on **Nginx** inside a VMware Ubuntu lab environment, accompanied by an automated Python health-check script (`check.py`) and layered fault diagnostics documentation.

---

## 1. Project Overview (v2)
* Displays 10 realistic IT support requests (`ID`, `Title`, `Category`, `Priority`, `Status`) tailored to IT infrastructure operations (Network, Printers, OS / System, Servers & Virtualization, Software & Inventory, IP Phones, Access, Email).
* Supports adding new requests with empty-title validation, live status summary counters (`Total`, `New`, `In Progress`, `Completed`), real-time title search, and status filtering.
* Includes a **Reset Demo Data** button to restore the default 10 items.
* **Persistence Note:** Data is stored locally in the browser (`localStorage`) and persists across page refreshes on the same browser without requiring a backend database.

---

## 2. Prerequisites

### Option A: Local Reviewer Machine (Standalone — No Lab Network Required)
* Modern web browser (Chrome, Firefox, Edge).
* **Python 3.8+** (to serve the static frontend locally and inspect/run `check.py`).

### Option B: VMware Host-Only Lab Environment
* **VMware Workstation** configured with a Host-Only subnet (`192.168.74.0/24`).
* Two Ubuntu VMs: `ubuntu-server` and `ubuntu-client` with `nginx`, `openssh-server`, `ufw`, `python3`, and `curl`.

---

## 3. Lab Setup & Access

* **Server VM (`ubuntu-server`):** `192.168.74.130/24` (Interface `ens33`, MTU `1400`, Nginx serving `/var/www/html/index.html`)
* **Client VM (`ubuntu-client`):** `192.168.74.129`
* **Lab Access URL (from Client):** `http://192.168.74.130` (or `http://lab-server.local` if mapped in `/etc/hosts`)
* **Firewall (`UFW`):** Active — allows `22/tcp` (OpenSSH) and `80,443/tcp` (Nginx Full) only.

---

## 4. Verification & Health Check (`check.py`)

### A. Automated Health Check Script
`check.py` verifies both the `nginx` systemd service status and an `HTTP 200 OK` response from `http://127.0.0.1` using explicit timeouts (5 seconds):
```bash
python3 check.py
echo "Exit Code: $?"
```
* **Healthy State:** Outputs `OK` and returns exit code `0`.
* **Simulated Service Failure (`sudo systemctl stop nginx`):** Reports failure within timeout bounds and returns exit code `1`.

### B. Client & Layered Fault Verification
* **End-to-End Check (from `ubuntu-client`):** `ping -c 3 192.168.74.130` (`0% packet loss`) and `curl -I http://192.168.74.130` (`HTTP/1.1 200 OK`).
* **Service Fault vs. Network Fault:** Stopping `nginx` keeps `ping` working while `curl` returns `Connection refused`; disconnecting the VMware NIC causes both `ping` and `curl` to fail while `systemctl is-active nginx` remains `active` locally.

---

## 5. Restoration & Backup

1. **Snapshot Revert (Configuration / File Recovery):**
   * In VMware Workstation, go to **VM → Snapshot → Snapshot Manager**, select the verified baseline snapshot, and click **Go To** to restore the server state and verify `HTTP 200 OK` from `ubuntu-client`.
2. **Standalone Backup VM Restoration:**
   * Power on the cloned/exported standalone backup VM (verifying no IP conflict), confirm `sudo systemctl is-active nginx` is `active`, and verify `curl -I http://<backup-ip>` returns `HTTP/1.1 200 OK`.

---

## 6. Graceful Shutdown

To safely power off the lab VMs without disk corruption:
```bash
sudo shutdown -h now
```
Run on both `ubuntu-server` and `ubuntu-client` and wait for complete power-off before closing VMware Workstation.
