#  File Rename Script
# 
import os 
old_file= r"C:\Users\ksath\OneDrive\Desktop\CAPGEMINI-04\automationscripts\data.txt"
new_file=os.path.join(os.path.dirname(old_file),"new_data.txt")
os.rename(old_file, new_file)

print("File renamed successfully!")

with open("Automation_output.txt","a")as file:
    file.write(f"File renamed successfully from data.txt to new_data.txt\n")