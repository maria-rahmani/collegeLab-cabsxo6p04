x = int(input("Enter the number:"))

start = 10 ** (x - 1)
end = 10**x - 1

def narcissistic(num):
    count = 0
    digitSum = 0
    originalNum = num
    temp = num
    while num > 0:
        num = num//10
        count += 1
    while temp > 0:
        digitSum += (int(temp % 10) ** count)
        temp /= 10
    
    if originalNum == digitSum:
        return 1
    else:
        return 0
    
for i in range(start, end + 1):
    if narcissistic(i) == 1:
        print(f"{i}")

