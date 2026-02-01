# Summation of all arguments passed to the function
def add_all(*args):
    sum=0
    for i in args:
        sum=sum+i
    return sum
print(add_all(1,2,3,4,5))

