# Automatic File Backup Script
import shutil
import datetime
import time
import os

src = r"C:\Users\ksath\OneDrive\Desktop\CAPGEMINI-04\automationscripts\new_data.txt"


backup_root = r"C:\Users\ksath\OneDrive\Desktop\CAPGEMINI-04\automationscripts\backup"
os.makedirs(backup_root, exist_ok=True)

while True:
    now = datetime.datetime.now()

    if now.hour == 12 and now.minute == 17:
        dst = os.path.join(
            backup_root,
            "data_backup_" + now.strftime("%Y%m%d_%H%M%S") + ".txt"
        )

        shutil.copy(src, dst)
        print("Backup created:", dst)
        with open("Automation_output.txt","a")as file:
            file.write(f"Backup created: {dst}\n")
        time.sleep(60)  

    time.sleep(1)