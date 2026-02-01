#  System Resource Monitor
import psutil
import shutil
import time 

total, used, free = shutil.disk_usage("/")

t=total // (1024**3)
u=used // (1024**3)
f=free // (1024**3)
print("Disc Usage\n")
print("Total Storage:", t, "GB")
print("Used Storage:", u, "GB")
print("Free Storage:", f, "GB")

cpu_usage = psutil.cpu_percent(interval=1)
print(f"CPU Usage : {cpu_usage}% \n")

memory=psutil.virtual_memory()
mt = memory.total // (1024**3)
mu= memory.used // (1024**3)
mf= memory.used // (1024**3)

print("memory usage :")
print("memory tota:",mt)
print("memory used",mu)
print("memory free",mf)
print(f"memory percent : {memory.percent}")

with open("Automation_output.txt","a") as file:
    file.write("Disc Usage\n")
    file.write(f"Total Storage: {t} GB\n")
    file.write(f"Used Storage: {u} GB\n")
    file.write(f"Free Storage: {f} GB\n")
    file.write(f"CPU Usage : {cpu_usage}% \n")
    file.write("Memory Usage\n")
    file.write(f"memory total : {mt} \n")
    file.write(f"memory used {mu}\n")
    file.write(f"memory free {mf}\n")
    file.write(f"memory percent {memory.percent}")
print("Added to successfully")