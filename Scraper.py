import requests
from datetime import datetime


def fetch_filter_and_log_threats():
    url = "https://urlhaus.abuse.ch/downloads/text/"
    print("Connecting to URLHaus to fetch latest threat data...")

    try:
        response = requests.get(url, timeout=10)

        if response.status_code == 200:
            print("Successfully connected! Parsing data...\n")
            lines = response.text.splitlines()

            # Filter out comments and empty lines
            malicious_urls = [line for line in lines if line and not line.startswith("#")]

            # Target high-risk file downloads
            target_extensions = (".exe", ".apk", ".zip", ".msi")
            filtered_urls = [url for url in malicious_urls if url.endswith(target_extensions)]

            # Get the current date and time for our research log
            timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

            # Print to terminal
            print(f"--- Analytics Summary ({timestamp}) ---")
            print(f"Total Active Threats Evaluated: {len(malicious_urls)}")
            print(f"High-Risk File Downloads Identified: {len(filtered_urls)}\n")

            # --- NEW FEATURE: AUTOMATED LOGGING ---
            # Open logs.txt in 'append' mode ('a') so we don't erase previous runs
            with open("logs.txt", "a") as log_file:
                log_file.write(f"\n=========================================\n")
                log_file.write(f"Threat Intelligence Scan Log - {timestamp}\n")
                log_file.write(f"Total Threats Evaluated: {len(malicious_urls)}\n")
                log_file.write(f"High-Risk URLs Flagged: {len(filtered_urls)}\n")
                log_file.write(f"=========================================\n")

                # Write the top 10 flagged URLs to the file
                for index, item in enumerate(filtered_urls[:10], start=1):
                    log_file.write(f"{index}. {item}\n")

            print("Successfully saved threat intelligence logs to 'logs.txt'!")

        else:
            print(f"Failed to fetch data. HTTP Status Code: {response.status_code}")

    except Exception as e:
        print(f"An error occurred: {e}")


if __name__ == "__main__":
    fetch_filter_and_log_threats()