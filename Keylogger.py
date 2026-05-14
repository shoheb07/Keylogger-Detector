import psutil
import time

# Suspicious Keywords
suspicious_keywords = [
    "keylogger",
    "hook",
    "keyboard",
    "logger",
    "spy"
]

print("Keylogger Detector Started...\n")

while True:

    found = False

    # Scan Running Processes
    for process in psutil.process_iter(['pid', 'name']):

        try:

            process_name =
                process.info['name'].lower()

            # Check Suspicious Keywords
            for keyword in suspicious_keywords:

                if keyword in process_name:

                    print(
                        f"⚠️ Suspicious Process Detected:"
                    )

                    print(
                        f"PID: {process.info['pid']}"
                    )

                    print(
                        f"Process: {process.info['name']}\n"
                    )

                    found = True

        except:
            pass

    if not found:
        print("✅ No Suspicious Processes Found")

    print("-" * 40)

    # Scan Every 10 Seconds
    time.sleep(10)
