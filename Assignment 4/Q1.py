#1. WAP to print all even numbers until n.

print("While loop")
n = int(input("enter number:"))
i = 2
while i <= n:
    print(i)
    i += 2

print("For loop")
for i in range(2,n+1,2):
    print(i)