# Ping Multiple Servers Script
import os
servers=["8.8.1.7","google.com","yahoo.com"]
for s in servers:
    res=os.system(f"ping -n 1{s} > nul")
    if res==0:
       print(f"{s} is up")
    else:
      print(f"{s} is down")
with open("Automation_output.txt","a")as file:
    file.write(f"Pinged servers: {servers}\n")