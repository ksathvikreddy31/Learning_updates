# UPPER FUNCTION
string = "sathvik"
print(string.upper())

# TITLE FUNCTION
msg="hello,world"
print(msg.title())

# SPLIT FUNCTION
newmsg=msg.split(",")[0]
print(newmsg)

# MINI PROJECTS
# Mp-01:promo code validation

promomcode="use ZOMOMTO1105 to get 10% off on your first order"

promom=promomcode.split(" ")[1]
if(promom.count("ZOMOM")>0):
    print("Valid Promo Code")
else:           
    print("Invalid Promo Code")

full_name="sathvik Reddy"
newnames=full_name.split()
list=[]
for name in newnames:
    list.append(name.capitalize()[0])
    # print(name[0])

print("".join(list))

# MP-02:ATTENDENCE & MARKS
attendence=int(input("Enter the attendence"))
marks=int(input("Enter the marks"))

if(attendence>=75 and marks>=50):
    print("Eligible to write exam")
else:
    print("Not Eligible to write exam")
# MP-03: RECHARGE PACKAGE

rechargepackge=int(input("Enter the recharge package"))
if(rechargepackge==399):
    print("You have 1.5GB data per day && addititonal 100SMS && additional 2gb data ")
else:
    print("Package doesnot contain these benefits")

# MP-04: discount on billing date
# weekend spent above 1000 and weekedn and user is gold member on billing date
goldmem=["sathvik","pranay","rohith","aravind"]
weekends=["saturday","sunday"]
amount=int(input("Enter the amount spent on weekend"))
day=input("Enter the day")
name=input("Enter the name")
if(amount>1000 and day.lower() in weekends and name.lower() in goldmem):
    print("You are eligible for 10% discount")
    discount=(10/100)*amount
    print("The discount amount is:",discount)
    print("The final amount to be paid is:",amount-discount)
else:
    print("You are not eligible for discount")

# MP-05  Password checking
password1="sathvik123"
password=input("Enter the password")
i=0
while i>=0 and i<3:
    if(password1==password):
        print("Login Successful")
        break
    else:
        print("Incorrect Password")
        i=i+1
        password=input("Re-enter the password")
    if(i==3):
        print("Login Failed. Try again later.")


# MP-06 Append items to a list until user types "done"
lis=[]

while(True):
    s=input("enter the items")
    if(s=="done"):
        break
    lis.append(s)
for i in lis:
    print(i)


