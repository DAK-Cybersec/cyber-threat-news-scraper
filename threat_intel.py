
def check_ip_reputation(ip):
    malicious_ips = ["192.168.1.1", "10.0.0.5"]

    if ip in malicious_ips:
        return "Malicious"
    else:
        return "Safe"