# 10. WAP to check if given number is Perfect Number.
# perfect number - perfect number is an number who's sum of its divisor is equal to the actual number


n = int(input("enter number to be checked:"))
sum = 0

for i in range(1,n):
    if n % i == 0:
        sum  +=i

if sum == n:
    print(f"{n} is an perfect number ")
else:
    print(f"{n} is not an perfect number")