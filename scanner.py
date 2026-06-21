
import os

def scan_ip(ip):
    print(f"\n🔍 Scanning IP: {ip}")
    os.system(f"nmap -F {ip}")