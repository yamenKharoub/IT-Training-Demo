# IT Training Demo (Version 1)

A lightweight support ticket prototype deployed on Nginx inside a VMware Ubuntu lab environment.

## Project Overview (v1)
- Displays 10 fictional IT support requests (`ID`, `Title`, `Category`, `Priority`, `Status`).
- Supports real-time title search and filtering by status (`New`, `In Progress`, `Completed`).
- Note: Data is stored locally in the browser and is not shared between users.

## Lab Setup & Access
- **Server VM (`ubuntu-server`):** `192.168.74.128` (Running Nginx serving `/var/www/html/index.html`)
- **Client VM (`ubuntu-client`):** `192.168.74.129`
- **Access URL from Client:** `http://192.168.74.128`

## Local Run Instructions
To view the interface locally without the VM network, open `index.html` directly in any modern web browser.
