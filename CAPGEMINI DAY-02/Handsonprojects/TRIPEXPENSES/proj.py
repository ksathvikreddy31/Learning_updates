import main
import totalexpense
import personalinfo
pi = []
pi.append(
    personalinfo.personalinfo(
        name=main.name,
        phno=main.phno1,
        email=main.email1
    )
)
for i in pi:
    print(i)
print(
    "Total expense is:",
    totalexpense.totalexpense(main.food, main.travel, main.stay)
)
