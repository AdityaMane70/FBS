# 6. WAP to check if a given number is prime number or not.
n = int(input("Enter a number: "))

i = 2

while i < n:
    if n % i == 0:
        print("not a prime number")
        break
    i += 1
else:
    print("a prime number")
