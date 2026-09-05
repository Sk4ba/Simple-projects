failed_attempts = 0

print("=== SERVER AUTH SCANNER ===")
while True:
    log_in = input("Enter log entry (or 'EXIT' to quit): ")
    if log_in == "EXIT":
        print("Scan completed manually.")
        break
    elif ":" not in log_in:
        print("MALFORMED LOG: Missing colon delimiter! \n")
        continue
    else:
        split_log = log_in.split(":")
        if len(split_log) != 2:
            print("Invalid input!")
            continue
        else:
            ip_address = split_log[0]
            status = split_log[1].upper()

    #status evaluation
    if status == "SUCCESS":
        print(f"Authentication successful from {ip_address} \n")
        continue
    elif status == "FAILED":
        failed_attempts += 1
        print(f"WARNING: Failed login attempt from {ip_address}! Total failures: {failed_attempts} \n")
    else:
        print("UNKNOWN STATUS: Skipping record. \n")
        continue

    if failed_attempts == 3:
        print(f"SECURITY ALERT: 3 failed attempts detected! IP {ip_address} BLOCKED.")
        break