### Project: Traffic Analysis Report (Brute-Force Detection)
# Description

In this project, a network capture (PCAP file) was analyzed using Wireshark to identify evidence of a brute-force attack.
The capture contains only TCP and FTP protocol traffic. The analysis focuses on detecting repeated failed FTP login attempts that indicate brute-force behavior.

# Tech Stack
Wireshark
Tcpdump

* Protocols: TCP, FTP

# Objective:
To analyze FTP traffic and identify:
High volume of failed login attempts
Repeated authentication requests
Suspicious source IP performing brute-force attack

# Files

bruteforce.pcap – Network capture file
README.md – Project documentation

# Methodology
1) Open PCAP File
    Open Wireshark

Load the file: bruteforce.pcap

2) Apply Protocol Filters

    Show only FTP traffic:  
        ftp

    Show only TCP traffic:

        tcp

    Show failed FTP logins:

        ftp.response.code == 530

    Show successful FTP logins:

        ftp.response.code == 230

3) Identify Brute-Force Pattern

    Observe repeated USER and PASS commands
    Look for multiple 530 Login incorrect responses
    Check if a single source IP is making continuous login attempts


# Conclusion

This analysis confirms the presence of a brute-force attack against an FTP service based on:
Multiple failed login attempts
Repeated TCP connections
Consistent attacker behavior
The project demonstrates practical skills in:
Network traffic analysis
Attack detection using Wireshark
Protocol-level forensic investigation

## Key Wireshark Filters Used
    Purpose	Filter
    FTP traffic	ftp
    TCP traffic	tcp
    Failed login	ftp.response.code == 530
    Successful login	ftp.response.code == 230

    