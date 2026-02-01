# Printing Names and Ages using **kwargs
def  print_name(**kwargs):
    for key,value in kwargs.items():
        list.append(f'{key}:{value}')
    return list
list=[]
n=int(input("enter the number of people data to be entered:"))
for i in range(n):
    firstname=input("Enter the first name:")
    lastname=input("Enter the last name:")
    age=int(input("Enter the age:"))
    print_name(firstname=firstname,lastname=lastname,age=age)
for i in list:
    print(i)