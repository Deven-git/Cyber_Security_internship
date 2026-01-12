import socket
target_ip = input("Enter target IP: ")
print(f"\nScanning target: {target_ip}\n")
for port in range(1, 65536):
    sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    sock.settimeout(0.5)
    try:
        result = sock.connect_ex((target_ip, port))
        if result == 0:
            try:
                service = socket.getservbyport(port)
            except:
                service = "Unknown service"
            print(f"[OPEN] Port {port} ({service})")
        elif result == 111 or result == 10061:
            pass
    except socket.timeout:
        pass
    except socket.error:
        pass
    finally:
        sock.close()
