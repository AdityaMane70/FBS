# 3.WAP to print sum of series upto n.
print("while loop")

n = int(input("enter number:"))
i = 1
sum = 0
while (i <= n):
    sum += i
    i += 1
print(f" sum of number from 1 to {n} is {sum}")

print("\nfor loop")

n = int(input("enter number:"))
for i in range(i,n+1):
    sum += i
print(sum)