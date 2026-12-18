# 4.WAP to print factorial of a number
n = int(input("enter number:"))
fact = 1
i = 1
while i <= n:
    fact *= i
    i += 1
print(f"Fatorial of {n} is:",fact)

ni = int(input("enter number:"))
fact = 1
for i in range(1,ni+1):
    fact *= i
print(fact)