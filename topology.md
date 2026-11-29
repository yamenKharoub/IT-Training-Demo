# Lab Network Topology

+-----------------------------------+          +-----------------------------------+
|            Client VM              |          |          Web Server VM            |
|-----------------------------------|          |-----------------------------------|
| Hostname: ubuntu-client           |          | Hostname: ubuntu-server           |
| OS: Ubuntu Linux                  |          | OS: Ubuntu Linux                  |
| IP: 192.168.74.129/24             |          | IP: 192.168.74.128/24             |
| MAC: 00:0c:29:67:70:a6            |          | MAC: 00:0c:29:dc:79:19            |
| Browser: Firefox                  |          | Service: Nginx (Port 80)          |
+-----------------+-----------------+          +-----------------+-----------------+
                  |                                              |
                  +------- VMware Virtual Network (VMnet) -------+
                                  192.168.74.0/24
                               HTTP GET / Port 80
