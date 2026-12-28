# 7. Write a program to solve the following series :
# a. 1! + 2! + 3! + 4! + .....n!

n = int(input("enter how many number series you want:"))
i = 1
sum = 0

fact = 1

while i <= n:
    fact *= i
    sum += fact
    i += 1
print(f"sum of 1! + 2! + 3! + 4! + .....n! for n={n} is {sum}")

# b. N + N^2 + N^3+N^4 .....+N^N (here ^ means exponent)

n = int(input("enter sum of how many number's exponential you want:"))
sum = 0

for i in range(1,n+1):
    sum += n**i

print(sum)

# c. Find the sum of a geometric series from 1 to n where the common ratio is 2.

n = int(input("enter how many numbers series you want:"))
i = 1
num = 1
sum = 0

while i <= n:
    sum += num
    num *= 2
    i += 1
print(f"sum of a geometric series from 1 to {n} where the common ratio is 2 is {sum}")

# d. S = a + a2 / 2 + a3 / 3 + ...... + a10 / 10

n = int(input("enter an number:"))
s = 0

for i in range(1,11):
    s += (n**i) / i

print(f" sum of series S = a + a2 / 2 + a3 / 3 + ...... + a10 / 10 for a={n} is {s}")

# e. x - x2/3 + x3/5 - x4/7 + .... to n terms
n=int(input("enter how many terms you want:"))
x=int(input("inpuet value of x:"))
sum=0

for i in range(1,n+1):
    if i % 2 == 0:
        sum -= (x**i) / (2**(i-1))
    else:
        sum += (x**i) / (2**(i-1))

print(f"sum of x - x2/3 + x3/5 - x4/7 + .... to n for n={n} terms and x={x} is {sum}")