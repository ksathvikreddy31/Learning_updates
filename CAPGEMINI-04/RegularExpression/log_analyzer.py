import re

error_pattern = r"ERROR.*"

with open("log-files.log", "r") as log_file:
    with open("error_report.txt", "w") as output:
        for line in log_file:
            if re.search(error_pattern, line):
                output.write(line)

print("Error analysis completed.")
