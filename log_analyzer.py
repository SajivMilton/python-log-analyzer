import re

with open("/var/log/syslog", "r") as logfile:
    lines = logfile.readlines()

errors = [line for line in lines if re.search(r"(error|fail|warn)", line, re.IGNORECASE)]

with open("log_summary.txt", "w") as f:
    for e in errors:
        f.write(e)

print("Log summary generated: log_summary.txt")