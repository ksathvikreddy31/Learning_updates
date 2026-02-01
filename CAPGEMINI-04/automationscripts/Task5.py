# Folder Cleanup Automation

import os

folder_path = r"C:\Users\ksath\OneDrive\Desktop\CAPGEMINI-04\automationscripts\cleaningfolder"

temp_extensions = [".tmp", ".temp", ".log", ".bak"]
deleted_files = 0

if os.path.exists(folder_path):
    for file_name in os.listdir(folder_path):
        file_path = os.path.join(folder_path, file_name)

        if os.path.isfile(file_path):
            for ext in temp_extensions:
                if file_name.lower().endswith(ext):
                    os.remove(file_path)
                    deleted_files += 1
                    break

    with open("Automation_output.txt", "a") as log_file:
        log_file.write(
            f"Cleanup completed. {deleted_files} temp files removed.\n"
        )

else:
    with open("Automation_output.txt", "a") as log_file:
        log_file.write(
            f"Folder not found: {folder_path}\n"
        )
