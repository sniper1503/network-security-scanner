import socket
import sys
from datetime import datetime

def scan_port(ip, port):
    try:
        sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        sock.settimeout(0.5)
        result = sock.connect_ex((ip, port))
        if result == 0:
            try:
                banner = sock.recv(1024).decode().strip()
                return True, banner
            except:
                return True, "No banner"
        sock.close()
    except:
        pass
    return False, None

def main():
    print("-" * 50)
    print("Advanced Network Security Scanner")
    print("-" * 50)
    target = input("Enter target IP or Hostname: ")
    try:
        target_ip = socket.gethostbyname(target)
    except socket.gaierror:
        print("\n[!] Invalid Hostname. Exiting...")
        sys.exit()

    print(f"Scanning Target: {target_ip}")
    print(f"Scanning started at: {str(datetime.now())}")
    print("-" * 50)

    common_ports = [21, 22, 23, 25, 53, 80, 110, 135, 139, 443, 445, 3306, 3389, 8080]

    for port in common_ports:
        is_open, banner = scan_port(target_ip, port)
        if is_open:
            print(f"[+] Port {port}: OPEN | Service Info: {banner}")

    print("-" * 50)
    print("Scanning Completed.")

if __name__ == "__main__":
    main()
