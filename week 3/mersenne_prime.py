num = int(input("Enter a prime number :"))

# mersenne prime: n = 2^k - 1
k = 0

temp = num + 1

while temp % 2 == 0:
    k += 1
    temp = temp / 2

if temp == 1:
    print("Number is in the form 2^k - 1 where k = ", k, "that is mersenne prime.")
else:
    print("Number is not mersenne prime.")



