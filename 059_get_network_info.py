
import socket

def get_network_info():
    \"""Gets local hostname and IP address.\"""
    hostname = socket.gethostname()
    ip_address = socket.gethostbyname(hostname)
    return hostname, ip_address

if __name__ == "__main__":
    host, ip = get_network_info()
    print(f"Hostname: {host}")
    print(f"IP Address: {ip}")
