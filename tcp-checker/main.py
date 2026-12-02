
import socket

print("=" * 45)
print("       TCP PORT CONNECTIVITY CHECKER")
print("=" * 45)

# 1. Get hostname from user
target = input("\nEnter hostname or IP address: ").strip()

# 2. Get port number
try:
    port = int(input("Enter TCP port number: "))

    if not 1 <= port <= 65535:
        print("Error: Port must be between 1 and 65535.")
        raise SystemExit

except ValueError:
    print("Error: Please enter a valid port number.")
    raise SystemExit

# 3. Attempt TCP connection
print(f"\nChecking {target}:{port} ...")

try:
    with socket.create_connection(
        (target, port),
        timeout=3
    ) as connection:

        print("\n[+] TCP connection successful!")
        print(f"[+] Host: {target}")
        print(f"[+] Port: {port}")
        print("[+] Status: OPEN / REACHABLE")

except ConnectionRefusedError:
    print("\n[-] Connection refused.")
    print("[-] Status: CLOSED or REJECTED")

except socket.timeout:
    print("\n[-] Connection timed out.")
    print("[-] Status: NO RESPONSE")

except socket.gaierror:
    print("\n[-] Hostname could not be resolved.")

except OSError as error:
    print(f"\n[-] Network error: {error}")

print("\nTCP check completed.")
