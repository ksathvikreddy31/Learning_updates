#  CSV Report Generator
import csv

with open("report.csv", "w", newline="") as file:
    writer = csv.writer(file)
    writer.writerow(["Name", "Age", "City"])
    writer.writerow(["Sathvik", 21, "Hyderabad"])
    writer.writerow(["Pranay", 24, "Delhi"])
    writer.writerow(["Rohith",20,"pune"])

print("CSV report created")