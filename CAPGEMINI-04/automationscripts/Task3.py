# Log File Error Extractor
with open("log.log", "r") as file:
    for line in file:
        if "ERROR" in line:
            error_line = line.strip()
            print(error_line)

            with open("Automation_output.txt", "a") as out:
                out.write(f"Error: {error_line}\n")
print("added to file")