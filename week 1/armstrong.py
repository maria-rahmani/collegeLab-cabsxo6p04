num = int(input("Enter a Positive Number:"))
count = 0
digitSum = 0
originalNum = num
temp = num
if num < 1:
    print("Invalid Input! Please enter a positive number.")
    exit()
while num > 0:
    num = num//10
    count += 1
while temp > 0:
    digitSum += (int(temp % 10) ** count)
    temp /= 10
    
if originalNum == digitSum:
    print("It is an armstrong number!")
else:
    print("It is not an armstrong number!")
