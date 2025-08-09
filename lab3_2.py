#Create a function power(base, exponent=2) that returns the result of base raised to the power of
#exponent.Demonstrate it with and without the exponent argument.

def findpower(num,power):
    return num**power 

num=int(input("Enter a number:"))
power=int(input("Enter the power number is to be raised to:"))
result=findpower(num,power)
print(result)
