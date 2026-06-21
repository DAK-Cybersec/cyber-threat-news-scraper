
from analyzer import analyze_logs
from threat_intel import check_ip_reputation
from scanner import scan_ip

failed, emails = analyze_logs("logs.txt")

print("=== Threat Report ===\n")

# Show suspicious IPs
for ip, count in failed.items():
    if count >= 2:
        status = check_ip_reputation(ip)
        print(f"Suspicious IP: {ip} | Attempts: {count} | Status: {status}")
        scan_ip(ip)

print("\nPhishing Emails Detected:\n")

# Show phishing emails
for email in emails:
    print(email)