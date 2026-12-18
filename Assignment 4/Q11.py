# 11. WAP to check if given number Strong Number
# Strong number - strong number is an number who's sum of factorial of each indivisual digit is equal to actual number

n = int(input("enter number ti be tested:"))
num = n
sum = 0

while n > 0:
    digit = n % 10
    fact = 1

    for i in range(1,digit+1):
        fact *= i

    sum += fact
    n = n // 10

if sum == num :
    print(f"{num} is an strong number")
else:
    print(f"{num} is not an strong number")

