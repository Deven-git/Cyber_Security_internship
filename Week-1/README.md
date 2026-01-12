# Port Scanner Project

## Introduction
In this Port Scanner project, a Metasploitable2 virtual machine is used as the target system.  
Port scanning is performed using Python-based scripts (Socket) and verified using the Nmap tool.

A port scanner helps identify open ports and the services running on them. Since a system has a total of 65,535 ports, this project demonstrates both full-port scanning and selected-port scanning techniques.

---

## Project Description
The objective of this project is to develop scripts that scan open ports on a target IP address and identify running services.  
The scanner also handles timeouts and refused connections to ensure smooth and uninterrupted execution.

---

## Tech Stack
- Python (Socket module)
- Nmap
- Metasploitable2 (Target Machine)

---

## Hints Implemented
- **Timeout handling** using socket timeouts and packet response checks
- **Refused connection handling** using return codes and TCP flag analysis
- Ensured the script does not hang or crash during scanning

---

## 1. Socket-Based Port Scanner

Socket is a core networking interface in Python used to establish communication between two machines.  
In this project, sockets are used to scan TCP ports on a target IP address.

If a port is open, the script reports it along with the service name.  
If a port is closed or refuses the connection, the script safely ignores it and continues scanning.

### Key Components
- **AF_INET** – Specifies IPv4 addressing.
- **SOCK_STREAM** – Specifies TCP protocol.
- **settimeout()** – Prevents the script from waiting indefinitely on closed or filtered ports.
- **connect_ex()** – Attempts a connection and returns a status code instead of throwing an error.

---

## Port Scanning Modes

### Scan All Ports

for port in range(1, 65536):

### Scan Specific Ports

ports = [21, 22, 23, 25, 53, 80, 110, 139, 443, 445, 8080]
for port in ports:

### Sample Output (Socket Scanner)

Enter target IP: 192.168.247.131

Scanning target: 192.168.247.131

[OPEN] Port 21 (ftp)
[OPEN] Port 22 (ssh)
[OPEN] Port 23 (telnet)
[OPEN] Port 25 (smtp)
[OPEN] Port 53 (domain)
[OPEN] Port 80 (http)
[OPEN] Port 111 (sunrpc)
[OPEN] Port 139 (netbios-ssn)
[OPEN] Port 445 (microsoft-ds)
[OPEN] Port 512 (exec)
[OPEN] Port 513 (login)
[OPEN] Port 514 (cmd)
[OPEN] Port 1099 (Unknown service)
[OPEN] Port 1524 (ingreslock)
[OPEN] Port 2049 (nfsd)
[OPEN] Port 2121 (Unknown service)

# Note: The Script takes more time to scan all the ports.(That's why here is the some part of the scanning).

### Verification using Nmap

kali@kali:~$ nmap -p- 192.168.247.131

Starting Nmap 7.95 ( https://nmap.org ) at 2026-01-12 09:14 EST
Nmap scan report for 192.168.247.131
Host is up (0.0026s latency).
Not shown: 65505 closed tcp ports (reset)

PORT      STATE SERVICE
21/tcp    open  ftp
22/tcp    open  ssh
23/tcp    open  telnet
25/tcp    open  smtp
53/tcp    open  domain
80/tcp    open  http
111/tcp   open  rpcbind
139/tcp   open  netbios-ssn
445/tcp   open  microsoft-ds
512/tcp   open  exec
513/tcp   open  login
514/tcp   open  shell
1099/tcp  open  rmiregistry
1524/tcp  open  ingreslock
2049/tcp  open  nfs
2121/tcp  open  ccproxy-ftp
3306/tcp  open  mysql
3632/tcp  open  distccd
5432/tcp  open  postgresql
5900/tcp  open  vnc
6000/tcp  open  X11
6667/tcp  open  irc
6697/tcp  open  ircs-u
8009/tcp  open  ajp13
8180/tcp  open  unknown
8787/tcp  open  msgsrvr
37385/tcp open  unknown
48489/tcp open  unknown
51612/tcp open  unknown
55292/tcp open  unknown

MAC Address: 00:0C:29:B8:3A:00 (VMware)

Nmap done: 1 IP address (1 host up) scanned in 6.22 seconds


### Conclusion

This project demonstrates basic networking concepts such as TCP connections, port scanning, timeout handling, and service identification.
It provides a strong foundation for understanding how vulnerability scanners and penetration-testing tools work.
