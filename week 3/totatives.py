import math

num = int(input("Enter a number :"))
totatives = []

for i in range(1, num + 1):
    if math.gcd(i, num) == 1:
        totatives.append(i)

print(f"Totatives = {totatives}\nthe Euler's totients of {num} is {len(totatives)}")
