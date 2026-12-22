
import re
from pathlib import Path

LOG_FILE = Path("auth.log")
REPORT_FILE = Path("report.txt")

failed_attempts = 0
successful_attempts = 0
failed_users = {}

try:
    with LOG_FILE.open("r") as file:

        for line in file:

            # Count failed login attempts
            if "Failed password" in line:
                failed_attempts += 1

                # Handle invalid usernames first
                match = re.search(r"invalid user (\S+)", line)

                if match:
                    username = match.group(1)

                else:
                    # Handle normal usernames
                    match = re.search(r"Failed password for (\S+)", line)

                    if match:
                        username = match.group(1)
                    else:
                        continue

                # Update username failure count
                failed_users[username] = failed_users.get(username, 0) + 1

            # Count successful login attempts
            elif "Accepted password" in line:
                successful_attempts += 1


except FileNotFoundError:
    print("Error: auth.log was not found.")
    raise SystemExit(1)


# Calculate total authentication events
total_events = failed_attempts + successful_attempts

# Build report
report = [
    "=== AUTHENTICATION REPORT ===",
    f"Total events: {total_events}",
    f"Failed attempts: {failed_attempts}",
    f"Successful attempts: {successful_attempts}",
    "",
    "Failed attempts by username:"
]

for username, count in failed_users.items():
    report.append(f"{username}: {count}")


# Identify username with most failures
if failed_users:
    top_user = max(failed_users, key=failed_users.get)
    report.append("")
    report.append(
        f"Most failed attempts: {top_user} ({failed_users[top_user]})"
    )
else:
    report.append("No failed login attempts found.")


# Display report
final_report = "\n".join(report)

print(final_report)


# Save report to file
REPORT_FILE.write_text(final_report + "\n")

print(f"\nReport saved to {REPORT_FILE}")
