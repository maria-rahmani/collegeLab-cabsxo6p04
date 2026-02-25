import math

r = int(input("Enter r: "))
n = int(input("Enter n: "))

if math.gcd(r, n) != 1:
    print("Not defined.")
else:
    k = 1
    temp = r % n
    while temp != 1:
        temp = (temp*r) % n
        k += 1

print(f"Order of {r}modulo(n) is {k}.")
    
