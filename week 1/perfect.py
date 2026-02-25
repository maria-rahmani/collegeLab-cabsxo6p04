num = int(input("Enter a Positive Number:"))
divisor_sum = 0

if num < 1:
    print("Invalid Input! Please enter a positive number.")
    exit()

for i in range(1, num):
    if num % i == 0:
        divisor_sum += i
        
if num == divisor_sum:
    print("It is Perfect number!")
else:
    print("Not a perfcet number")
