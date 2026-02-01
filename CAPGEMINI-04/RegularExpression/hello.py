# # regular expressions
# import re
# text="python is powerful"
# result=re.match("python",text)
# if result:
#     print("match found :",result.group())


# text="my number is 1234567890 and 0987654321"
# number=re.findall("\d{10}",text)
# print(number)

# for match in re.finditer("\d{10}",text):
#     print("match found ar index",match.start(),"to",match.end())/

# text="my phone number is 1234567890"
# masked=re.sub("\d{6}","******",text)
# print(masked)


try:
    print("step1")
    a = int(input("Enter a number: "))
    b = int(input("Enter b number: "))
    res = a / b
    print("step2")
    print("Result:", res)

except Exception as e:
    print("Error: Division by zero is not allowed")

finally:
    print("Execution completed")


