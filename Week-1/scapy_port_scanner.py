from scapy.all import IP, TCP, sr1, conf
conf.use_pcap = False
import socket
target_ip = input("Enter target IP: ")
print(f"\nScanning target: {target_ip}\n")
ports = [21, 22, 23, 25, 53, 80, 110, 139, 443, 445, 8080]
for port in ports:
    try:
        packet = IP(dst=target_ip) / TCP(dport=port, flags="S")
        response = sr1(packet, timeout=1, verbose=0)
        if response is None:
            continue
        if response.haslayer(TCP):
            if response[TCP].flags == 0x12:
                try:
                    service = socket.getservbyport(port)
                except:
                    service = "Unknown service"
                print(f"[OPEN] Port {port} ({service})")
                rst_packet = IP(dst=target_ip) / TCP(dport=port, flags="R")
                sr1(rst_packet, timeout=1, verbose=0)
            elif response[TCP].flags == 0x14:
                pass
    except PermissionError:
        print("Run the script as root/administrator.")
        break
    except Exception:
        pass
