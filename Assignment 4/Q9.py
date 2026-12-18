# 9. WAP to print all numbers in a range divisible by a given number.
a = int(input("enter start:"))
b = int(input("enter end:"))
n = int(input("enter number to divide:"))
for i in range(a,b+1):
    if i % n == 0:
        print(i)