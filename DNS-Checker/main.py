import socket

target = input("Enter Lab Host Name: ").strip()

try:
    ip = socket.gethostbyname(target)
    print(f"hostname: {target}")
    print(f"Resolved IP: {ip}")
except socket.gaierror:
    print("Could not resolve Hostname.")