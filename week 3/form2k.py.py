num = int(input("Enter a number :"))
count = 0

while num % 2 == 0:
    count += 1
    num = num / 2

if num == 1:
    print("Number is in the form 2k where k = ", count)
else:
    print("Number is not in the form 2k")

