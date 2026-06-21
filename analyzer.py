
from collections import defaultdict

def analyze_logs(file):
    failed_attempts = defaultdict(int)
    phishing_emails = []

    with open(file, "r") as f:
        for line in f:
            # Detect failed logins
            if "Failed login" in line:
                ip = line.split(" - ")[0]
                failed_attempts[ip] += 1

            # Detect phishing emails
            if "EMAIL" in line:
                if "urgent" in line or "click here" in line or "verify" in line:
                    phishing_emails.append(line.strip())

    return failed_attempts, phishing_emails