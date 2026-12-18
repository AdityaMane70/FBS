# 2. WAP to print all odd numbers until n.
print("while loop")

n = int(input("enter number:"))
i = 1

while (i <= n):
    print(i)
    i += 2

print("\nfor loop")

for i in range(1,n+1,2):
    print(i)