num1 = int(input("Enter first number: "))
num2 = int(input("Enter second number: "))

while num2!= 0:
    temp = num1 % num2
    num1 = num2
    num2 = temp

if num1 == 1:
    print("The given two numbers are relatively prime.")
else:
    print("The given two numbers are not relatively prime.")
    
